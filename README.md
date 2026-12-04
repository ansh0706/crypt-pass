# crypt-pass

Utilitário interativo em Python no terminal para ofuscar/codificar senhas em arquivos `.key` usando chave hexadecimal e semente aleatória, com listagem e recuperação interativa[cite: 7].

Funciona em Linux, macOS e Windows[cite: 7].

## Instalação

Não requer dependências externas — utiliza apenas módulos nativos do Python (`configparser`, `getpass`, `os`, `random`, `string`, `time`)[cite: 7].

Execute o script diretamente:

```bash
python3 crypt_pass.py

```

## Recursos

* Geração automática ou definição manual de chave privada em hexadecimal (`Private.key`)


* Codificação de senhas com entrada oculta (`getpass`) e `seed` aleatória salva em arquivos `.key` dentro de `CryptPass/`


* Listagem numerada dos arquivos `.key` salvos e recuperação interativa da senha


* Menu interativo no terminal para criptografar, descriptografar ou trocar a chave



## Uso

Iniciar o menu interativo:

```bash
python3 crypt_pass.py

```

### Opções do menu

* `1` — Criptografar e salvar uma nova senha em arquivo `.key`


* `2` — Listar arquivos `.key` salvos e descriptografar o escolhido


* `3` — Criar ou substituir manualmente a `Private.key`


* `0` — Sair do programa
