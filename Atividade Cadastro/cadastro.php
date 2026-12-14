<?php
include "config.php";

$nome = $_POST["nome"];
$sobrenome = $_POST["sobrenome"];
$email = $_POST["email"];
$telefone = $_POST["telefone"];
$idade = $_POST["idade"];
$genero = $_POST["genero"];
$endereco = $_POST["endereco"];


$sql = "INSERT INTO usuarios (nome, sobrenome, email, telefone, idade, genero, endereco) VALUES (?, ?, ?, ?, ?, ?, ?)";

$cad = $envio->prepare($sql);
$cad->bind_param("sssssss", $nome, $sobrenome, $email, $telefone, $idade, $genero, $endereco);

if ($cad->execute()) {
    echo "Usuário Cadastrado!";
} else {
    echo "Erro: " . $cad->error;
}

$cad->close();
$envio->close();
?>