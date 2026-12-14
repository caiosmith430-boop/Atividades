<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <form action="cadastro.php" method="post">
        <h1>CADASTRAR</h1>
            <div>
                <label for="nome"> Nome: </label>
                <input type="text"id="nome" name="nome" placeholder="Digite seu nome">
            </div>
            <br>
            <div>
                <label for="email"> Sobrenome: </label>
                <input type="text"id="sobrenome" name="sobrenome" placeholder="Digite seu sobrenome">
            </div>  
            <br>
            <div>     
                <label for="email"> Email: </label>
                <input type="email"id="email" name="email" placeholder="Informe seu email">
            </div>  
            <br>
            <div>     
                <label for="telefone"> Telefone: </label>
                <input type="text"id="telefone" name="telefone" placeholder="Informe seu telefone">
            </div>  
            <br>
            <div>     
                <label for="idade"> Idade: </label>
                <input type="text"id="idade" name="idade" placeholder="Informe sua idade">
            </div>  
            <br>
            <div>     
                <label for="genero"> Gênero: </label>
                <input type="genero"id="genero" name="genero" placeholder="Informe seu gênero">
            </div> 
            <br>
            <div>     
                <label for="endereco"> Endereço: </label>
                <input type="endereco"id="endereco" name="endereco" placeholder="Informe seu endereço">
            </div> 
            
              
            <br><br>
            <button type="submit">CADASTRAR</button>
    </form>    
</body>
</html>
