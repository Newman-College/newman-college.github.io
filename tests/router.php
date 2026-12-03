<?php
// Test router for `php -S`: mimics the production .htaccess (headers, 404, private folder).
$root = getenv('WEBROOT') ?: dirname(__DIR__) . '/site';
$uri = rawurldecode(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH));
$lines = @file("$root/_headers", FILE_IGNORE_NEW_LINES) ?: [];
$in = false;
foreach ($lines as $l) {
    if (trim($l) === '/*') { $in = true; continue; }
    if ($in && trim($l) === '') break;
    if ($in && strpos($l, ':') !== false) header(str_replace('; upgrade-insecure-requests', '', trim($l)));
}
if (preg_match('#(^|/)(private|\.git)(/|$)#', $uri) || preg_match('#\.(bak|log|md|sh|py)$#i', $uri)) { http_response_code(403); echo "Forbidden"; return true; }
if ($uri === '/enquiry.php') { require "$root/enquiry.php"; return true; }
$f = realpath($root . $uri);
if ($f && is_dir($f)) $f = realpath("$f/index.html");
if (!$f || strpos($f, realpath($root)) !== 0 || !is_file($f)) { http_response_code(404); header('Content-Type: text/html; charset=utf-8'); readfile("$root/404.html"); return true; }
$types = ['html' => 'text/html; charset=utf-8', 'css' => 'text/css', 'js' => 'application/javascript', 'json' => 'application/json', 'xml' => 'application/xml',
  'txt' => 'text/plain', 'woff2' => 'font/woff2', 'jpg' => 'image/jpeg', 'jpeg' => 'image/jpeg', 'png' => 'image/png', 'webp' => 'image/webp', 'svg' => 'image/svg+xml',
  'ico' => 'image/x-icon', 'webmanifest' => 'application/manifest+json', 'php' => 'text/plain'];
$ext = strtolower(pathinfo($f, PATHINFO_EXTENSION));
header('Content-Type: ' . ($types[$ext] ?? 'application/octet-stream'));
// mimic .htaccess: caching and compression
if (in_array($ext, ['css','js','woff2','jpg','jpeg','png','webp','svg','ico'])) header('Cache-Control: public, max-age=2592000');
else header('Cache-Control: public, max-age=600, must-revalidate');
if (in_array($ext, ['html','css','js','json','xml','txt','svg','webmanifest'])) { ob_start('ob_gzhandler'); readfile($f); ob_end_flush(); return true; }
readfile($f);
return true;
