<?php
require_once __DIR__ . '/db.php';

$email = "gloria@dental.com";      // email i dentistit
$newPassword = "Dentistee1";     // password i ri

$hash = password_hash($newPassword, PASSWORD_DEFAULT);

$stmt = mysqli_prepare($conn, "UPDATE users SET password_hash=? WHERE email=?");
mysqli_stmt_bind_param($stmt, "ss", $hash, $email);
mysqli_stmt_execute($stmt);

echo "Done. Password updated for: " . htmlspecialchars($email);
