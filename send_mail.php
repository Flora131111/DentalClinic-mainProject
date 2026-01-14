<?php

require 'PHPMailer-master/src/PHPMailer.php';
require 'PHPMailer-master/src/SMTP.php';
require 'PHPMailer-master/src/Exception.php';

use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\SMTP;
use PHPMailer\PHPMailer\Exception;

function send_mail($to, $password) : void
{
    try {
        $mail = new PHPMailer(true);

        // Server settings
       $mail->SMTPDebug = 0;
$mail->isSMTP();
$mail->Host       = 'smtp.gmail.com';
$mail->SMTPAuth   = true;
$mail->Username   = 'dental.epoka@gmail.com';
$mail->Password   = 'urnfvcqndypdhssn';
$mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
$mail->Port       = 587;

$mail->SMTPOptions = [
  'ssl' => [
    'verify_peer' => false,
    'verify_peer_name' => false,
    'allow_self_signed' => true,
  ]
];


        // Recipients
        $mail->setFrom('dental.epoka@gmail.com', 'Klinika Dentare');
        $mail->addAddress($to);

        // Content
        $mail->Subject = 'Your account has been created';
        $mail->Body    = "Hello!\n\nYour account has been created.\n\nusername: $to\npassword: $password";

        $mail->send();

    } catch (Exception $e) {
        die("Mail error: " . $mail->ErrorInfo);
    }
}

function editAccount($to, $password) : void
{
    try {
        $mail = new PHPMailer(true);

        // Server settings
        $mail->SMTPDebug = 0; // vendose 2 nese do debug
        $mail->isSMTP();
        $mail->Host       = 'smtp.gmail.com';
        $mail->SMTPAuth   = true;
        $mail->Username   = 'dental.epoka@gmail.com';
        $mail->Password   = 'urnfvcqndypdhssn'; // APP PASSWORD (pa hapesira ne fund)
        $mail->SMTPSecure = PHPMailer::ENCRYPTION_SMTPS;
        $mail->Port       = 465;

        // Recipients
        $mail->setFrom('dental.epoka@gmail.com', 'Klinika Dentare');
        $mail->addAddress($to);

        // Content
        $mail->Subject = 'Your account has been edited';
        $mail->Body    = "Hello!\n\nYour account has been edited.\n\nusername: $to\npassword: $password";

        $mail->send();

    } catch (Exception $e) {
        die("Mail error: " . $mail->ErrorInfo);
    }
}
