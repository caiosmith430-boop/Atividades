<?php

$host = "localhost";
$usuario = "root";
$senha = "";
$banco = "atv_cadastro";

$envio = new mysqli($host, $usuario, $senha, $banco);

if ($envio->connect_error) {
    die("Erro de conexão: " . $envio->connect_error);
}

$envio->set_charset("utf8");
