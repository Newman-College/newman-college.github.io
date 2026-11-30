<?php
/**
 * Newman College, Thodupuzha — contact-form handler.
 *
 *   GET  enquiry.php?token=1   returns a short-lived, signed form token (JSON)
 *   POST enquiry.php           validates the enquiry and e-mails it to the college office (JSON reply)
 *
 * Protection: POST only, same-origin check, signed one-time token, minimum fill time, hidden honeypot
 * field, per-visitor rate limit, size limits, strict server-side validation, header-injection guard.
 * No secret is stored in this file. Settings live in enquiry-config.php OUTSIDE the web root (see
 * MAINTENANCE.md); without a secret the handler refuses to run.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');
header('Referrer-Policy: same-origin');

function reply(int $code, array $data): void
{
    http_response_code($code);
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

/* ---------- configuration ---------- */
$config = [];
$candidates = array_filter([
    getenv('NEWMAN_ENQUIRY_CONFIG') ?: null,
    dirname(__DIR__) . '/private/enquiry-config.php',   // one level above the web root (preferred)
    __DIR__ . '/private/enquiry-config.php',            // inside the web root, blocked by private/.htaccess
]);
foreach ($candidates as $c) {
    if (is_file($c)) { $config = (array) require $c; break; }
}
$cfg = array_merge([
    'secret'          => getenv('NEWMAN_ENQUIRY_SECRET') ?: '',
    'to'              => 'principal@newmancollege.ac.in',
    'from'            => 'website@newmancollege.ac.in',
    'allowed_hosts'   => ['newmancollege.ac.in', 'www.newmancollege.ac.in'],
    'data_dir'        => dirname(__DIR__) . '/private/enquiry-data',
    'rate_per_hour'   => 5,
    'store_copies'    => true,
    'retention_days'  => 180,
    'timezone'        => 'Asia/Kolkata',
    'topics'          => ['Admissions', 'Examinations', 'Academic programmes', 'Research', 'Alumni', 'General enquiry'],
], $config);

date_default_timezone_set((string) $cfg['timezone']);
umask(0027);                                            // logs and copies readable by the account only
if (strlen((string) $cfg['secret']) < 32 || stripos((string) $cfg['secret'], 'REPLACE') !== false) {
    reply(503, ['ok' => false, 'error' => 'The enquiry form has not been set up on this server yet. Please e-mail the college office.']);
}
$dataDir = rtrim((string) $cfg['data_dir'], '/');
if (!is_dir($dataDir) && !@mkdir($dataDir, 0750, true)) {
    reply(503, ['ok' => false, 'error' => 'The enquiry form is temporarily unavailable. Please e-mail the college office.']);
}
if (!is_file("$dataDir/.htaccess")) { @file_put_contents("$dataDir/.htaccess", "Require all denied\n"); }

function log_line(string $dir, array $row): void
{
    $row = ['t' => gmdate('c')] + $row;
    @file_put_contents("$dir/enquiry-" . gmdate('Y-m') . '.log', json_encode($row, JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX);
}

$ip = (string) ($_SERVER['REMOTE_ADDR'] ?? '0.0.0.0');
$ipHash = substr(hash_hmac('sha256', $ip, (string) $cfg['secret']), 0, 16);   // the address itself is never stored

/* ---------- same-origin check ---------- */
$host = strtolower(preg_replace('/:\d+$/', '', (string) ($_SERVER['HTTP_HOST'] ?? '')));
$allowed = array_map('strtolower', (array) $cfg['allowed_hosts']);
if (!in_array($host, $allowed, true) && !in_array($host, ['localhost', '127.0.0.1'], true)) {
    reply(403, ['ok' => false, 'error' => 'This form can only be used from the college website.']);
}
$origin = (string) ($_SERVER['HTTP_ORIGIN'] ?? '');
if ($origin !== '') {
    $oh = strtolower((string) parse_url($origin, PHP_URL_HOST));
    if ($oh !== $host) { reply(403, ['ok' => false, 'error' => 'This form can only be used from the college website.']); }
}

/* ---------- tokens ---------- */
function make_token(string $secret): string
{
    $payload = time() . '.' . bin2hex(random_bytes(12));
    return $payload . '.' . hash_hmac('sha256', $payload, $secret);
}

function token_ok(string $token, string $secret, string $dir): bool
{
    if (!preg_match('/^(\d{10})\.([a-f0-9]{24})\.([a-f0-9]{64})$/', $token, $m)) { return false; }
    if (!hash_equals(hash_hmac('sha256', "$m[1].$m[2]", $secret), $m[3])) { return false; }
    $age = time() - (int) $m[1];
    if ($age < 3 || $age > 7200) { return false; }
    $used = "$dir/used-tokens.txt";                       // one-time use
    $lines = is_file($used) ? file($used, FILE_IGNORE_NEW_LINES) : [];
    $keep = [];
    foreach ($lines as $l) {
        [$ts, $n] = array_pad(explode(' ', $l, 2), 2, '');
        if ($n === $m[2]) { return false; }
        if (time() - (int) $ts < 7200) { $keep[] = $l; }
    }
    $keep[] = time() . ' ' . $m[2];
    @file_put_contents($used, implode("\n", $keep) . "\n", LOCK_EX);
    return true;
}

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if ($method === 'GET' && isset($_GET['token'])) {
    reply(200, ['token' => make_token((string) $cfg['secret'])]);
}
if ($method !== 'POST') {
    header('Allow: POST');
    reply(405, ['ok' => false, 'error' => 'Method not allowed.']);
}
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 20000) {
    reply(413, ['ok' => false, 'error' => 'The message is too long.']);
}

/* ---------- rate limit ---------- */
$rateFile = "$dataDir/rate.json";
$rates = is_file($rateFile) ? (json_decode((string) file_get_contents($rateFile), true) ?: []) : [];
$now = time();
foreach ($rates as $k => $times) {
    $rates[$k] = array_values(array_filter((array) $times, fn($t) => $now - (int) $t < 3600));
    if (!$rates[$k]) { unset($rates[$k]); }
}
if (count($rates[$ipHash] ?? []) >= (int) $cfg['rate_per_hour']) {
    log_line($dataDir, ['ip' => $ipHash, 'result' => 'rate-limited']);
    header('Retry-After: 3600');
    reply(429, ['ok' => false, 'error' => 'Too many enquiries have been sent from your connection. Please try again in an hour, or e-mail the college office.']);
}

/* ---------- token, timing and honeypot ---------- */
if (!token_ok((string) ($_POST['token'] ?? ''), (string) $cfg['secret'], $dataDir)) {
    log_line($dataDir, ['ip' => $ipHash, 'result' => 'bad-token']);
    reply(403, ['ok' => false, 'error' => 'The form has expired. Please reload the page and try again.']);
}
if (trim((string) ($_POST['website'] ?? '')) !== '') {          // hidden field: only bots fill it
    log_line($dataDir, ['ip' => $ipHash, 'result' => 'honeypot']);
    reply(200, ['ok' => true, 'ref' => 'NC-' . strtoupper(bin2hex(random_bytes(3)))]);
}
if ((int) ($_POST['elapsed'] ?? 0) < 3000) {
    reply(400, ['ok' => false, 'error' => 'That was very quick. Please check your message and send it again.']);
}

/* ---------- validation ---------- */
function field(string $k, int $max): string
{
    $v = (string) ($_POST[$k] ?? '');
    if (!mb_check_encoding($v, 'UTF-8')) { return "\0"; }
    $v = str_replace(["\r\n", "\r"], "\n", $v);
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    return mb_substr(trim($v), 0, $max + 1);
}
$name    = field('name', 100);
$email   = field('email', 254);
$phone   = field('phone', 20);
$topic   = field('topic', 60);
$message = field('message', 3000);
$consent = (string) ($_POST['consent'] ?? '');

$err = [];
if (mb_strlen($name) < 2 || mb_strlen($name) > 100 || !preg_match("/^[\p{L}\p{M} .'’-]+$/u", $name) || str_contains($name, "\n")) {
    $err['name'] = 'Enter your name (letters, spaces, full stops, apostrophes and hyphens only).';
}
if ($email === '' || strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL) || preg_match('/[\r\n,;<>]/', $email)) {
    $err['email'] = 'Enter a valid e-mail address.';
}
if ($phone !== '' && !preg_match('/^\+?[0-9 ()-]{7,20}$/', $phone)) {
    $err['phone'] = 'Enter a phone number using digits, spaces, brackets or hyphens.';
}
if (!in_array($topic, (array) $cfg['topics'], true)) {
    $err['topic'] = 'Choose a topic from the list.';
}
if (mb_strlen($message) < 10 || mb_strlen($message) > 3000) {
    $err['message'] = 'Write a message of 10 to 3,000 characters.';
}
if ($consent !== 'yes') {
    $err['consent'] = 'Tick the box to let the college use your details to reply.';
}
if (preg_match_all('~https?://~i', $message) > 3) {
    $err['message'] = 'Please include no more than three web links.';
}
if ($err) {
    log_line($dataDir, ['ip' => $ipHash, 'result' => 'invalid', 'fields' => array_keys($err)]);
    reply(400, ['ok' => false, 'error' => 'Please correct the highlighted fields.', 'fields' => $err]);
}

/* ---------- send ---------- */
$ref = 'NC-' . gmdate('ymd') . '-' . strtoupper(bin2hex(random_bytes(3)));
$subject = mb_encode_mimeheader("Website enquiry: $topic [$ref]", 'UTF-8', 'Q');
$body = "A new enquiry was sent from the contact form on the college website.\n\n"
      . "Reference: $ref\nDate: " . date('j F Y, H:i') . "\nTopic: $topic\nName: $name\nE-mail: $email\n"
      . 'Phone: ' . ($phone !== '' ? $phone : 'not given') . "\n\n$message\n\n"
      . "--\nReply to this e-mail to answer the visitor directly.\n";
$headers = implode("\r\n", [
    'From: ' . mb_encode_mimeheader('Newman College website', 'UTF-8', 'Q') . ' <' . $cfg['from'] . '>',
    'Reply-To: ' . $email,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: newman-enquiry',
]);
$sent = @mail((string) $cfg['to'], $subject, $body, $headers, '-f' . $cfg['from']);

$rates[$ipHash][] = $now;
@file_put_contents($rateFile, json_encode($rates), LOCK_EX);

if ($cfg['store_copies']) {
    $copy = "$dataDir/enquiries-" . gmdate('Y-m') . '.jsonl';
    @file_put_contents($copy, json_encode(['ref' => $ref, 't' => gmdate('c'), 'topic' => $topic, 'name' => $name, 'email' => $email,
        'phone' => $phone, 'message' => $message, 'mailed' => $sent], JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX);
    foreach (glob("$dataDir/enquiries-*.jsonl") ?: [] as $f) {          // retention
        if (filemtime($f) < $now - 86400 * (int) $cfg['retention_days']) { @unlink($f); }
    }
}
log_line($dataDir, ['ip' => $ipHash, 'result' => $sent ? 'sent' : 'mail-failed', 'ref' => $ref, 'topic' => $topic]);

if (!$sent) {
    reply(500, ['ok' => false, 'error' => 'The message could not be delivered just now. Please try again later or e-mail ' . $cfg['to'] . '.']);
}
reply(200, ['ok' => true, 'ref' => $ref]);
