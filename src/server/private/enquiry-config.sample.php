<?php
/*
 * Copy this file to enquiry-config.php and fill in the values.
 * Best place: ONE LEVEL ABOVE the web root, e.g. /home/<account>/private/enquiry-config.php
 * (enquiry.php looks there first). Never commit the real file to a public repository.
 *
 * Make a secret with:  php -r "echo bin2hex(random_bytes(32)), PHP_EOL;"
 */
return [
    'secret'         => 'REPLACE-WITH-64-RANDOM-HEX-CHARACTERS',
    'to'             => 'principal@newmancollege.ac.in',      // where enquiries are delivered
    'from'           => 'website@newmancollege.ac.in',        // must be a mailbox on the college domain
    'allowed_hosts'  => ['newmancollege.ac.in', 'www.newmancollege.ac.in'],
    'data_dir'       => __DIR__ . '/enquiry-data',            // logs, rate limits and copies of enquiries
    'rate_per_hour'  => 5,
    'store_copies'   => true,
    'retention_days' => 180,                                  // keep in step with the Privacy Policy
];
