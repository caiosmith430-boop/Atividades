function logar(){
        const usuarios = [
            {usuario:"maria_cecilia", senha:"senhaforte123"},
            {usuario:"vitor", senha:"forte123"},
            {usuario:"joao", senha:"top10"},
            {usuario:"caio", senha:"cai107"},
            {usuario:"joana", senha:"jo000"},
            {usuario:"gabriela", senha:"gaby123"},
            {usuario:"carlos", senha:"car777"},
            {usuario:"ursula", senha:"ursu1"},
            {usuario:"anne", senha:"an@"},
            {usuario:"bruna", senha:"bruna023"},

        ];
        
        document.getElementById("formLogin").addEventListener("submit",function(log){

            log.preventDefault();
            const user = document.getElementById("user").value;  
            const pass = document.getElementById("pass").value;

            const logado = usuarios.find(x => x.usuario === user && x.senha === pass);

            if(logado){
                sessionStorage.setItem("usuarioLogado", logado.usuario);
                window.location.href = "pages/home.html";
            }else{
                alert("Usuário ou Senha Incorretos.");
            }
        });
    }
        
    