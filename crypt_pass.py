#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import configparser
import getpass
import os
import random
import string
import time

# Nome e versão do programa
#==========================
nome_prog = "crypt-pass"
ver = "1.0"

# Pasta onde ficam os arquivos de senha
#======================================
pasta = "CryptPass"
arq_chave = "Private.key"

# Garante que a pasta existe e retorna o caminho
#===============================================
def prep_pasta():
	if not os.path.exists(pasta):
		os.makedirs(pasta)
	return pasta

# Busca ou cria a chave privada em hexadecimal
#=============================================
def pegar_chave():
	cfg = configparser.ConfigParser()
	cfg.read(arq_chave)

	if cfg.has_option("Chave", "privada"):
		return cfg.get("Chave", "privada")

	# Gera chave aleatória em hex se não existir
	#===========================================
	bruta = "".join(random.choices(string.ascii_letters + string.digits, k=32))
	chave_hex = bruta.encode("utf-8").hex().upper()

	cfg["Chave"] = {"privada": chave_hex}
	with open(arq_chave, "w", encoding="utf-8") as f:
		cfg.write(f)

	print("Private.key criada.")
	return chave_hex

# Cria ou sobrescreve a chave privada manualmente
#================================================
def nova_chave():
	print("\nAviso: isso cria/substitui a Private.key.")
	resp = input("Continuar? [s/N]: ").strip().lower()
	if resp != "s":
		return

	valor = input("Digite a nova chave: ").strip()
	if not valor:
		print("Chave vazia. Cancelado.")
		return

	chave_hex = valor.encode("utf-8").hex().upper()
	cfg = configparser.ConfigParser()
	cfg["Chave"] = {"privada": chave_hex}
	with open(arq_chave, "w", encoding="utf-8") as f:
		cfg.write(f)

	print("Private.key salva.")

# Criptografa a senha e salva em um arquivo .key
#===============================================
def criptografar():
	chave_hex = pegar_chave()
	s1 = getpass.getpass("Senha: ")
	s2 = getpass.getpass("Repita a senha: ")

	if s1 != s2 or not s1:
		print("Senhas vazias ou diferentes.")
		return

	s_int = int(s1.encode("utf-8").hex(), 16)
	seed = random.randint(100000, 999999)
	c_int = int(chave_hex, 16)

	# Combina chave, senha e seed em hexadecimal
	#===========================================
	mestre = format((c_int * (s_int + seed)), "X")

	nome = f"senha_{time.strftime('%H%M%S_%d%m%Y')}.key"
	caminho = os.path.join(prep_pasta(), nome)

	cfg = configparser.ConfigParser()
	cfg["Dados"] = {
		"mestre": mestre,
		"seed": str(seed),
	}
	with open(caminho, "w", encoding="utf-8") as f:
		cfg.write(f)

	print(f"Salvo em: {caminho}")

# Lista os arquivos salvos e descriptografa o escolhido
#======================================================
def descriptografar():
	dir_vns = prep_pasta()
	arqs = sorted([a for a in os.listdir(dir_vns) if a.endswith(".key")])

	if not arqs:
		print("Nenhum arquivo de senha encontrado.")
		return

	print("\nArquivos encontrados:")
	for i, nome in enumerate(arqs, start=1):
		print(f"{i} - {nome}")

	idx = input("Número do arquivo (Enter para sair): ").strip()
	if not idx.isdigit():
		return

	pos = int(idx) - 1
	if pos < 0 or pos >= len(arqs):
		print("Número inválido.")
		return

	chave_hex = pegar_chave()
	caminho = os.path.join(dir_vns, arqs[pos])

	cfg = configparser.ConfigParser()
	cfg.read(caminho)

	mestre_int = int(cfg.get("Dados", "mestre"), 16)
	seed = int(cfg.get("Dados", "seed"))
	c_int = int(chave_hex, 16)

	s_int = (mestre_int // c_int) - seed
	senha_hex = format(s_int, "x")
	if len(senha_hex) % 2 != 0:
		senha_hex = "0" + senha_hex

	senha = bytes.fromhex(senha_hex).decode("utf-8", errors="replace")
	print(f"Senha: {senha}")

# Menu principal do programa
#===========================
def main():
	try:
		while True:
			print("============================")
			print(f"{nome_prog} v{ver}           [Ctrl+C] Sair")
			print("============================")
			print("1 - Criptografar senha")
			print("2 - Listar e descriptografar")
			print("3 - Definir nova Private.key")
			print("============================")

			op = input("Opção: ").strip()
			if op == "1":
				criptografar()
			elif op == "2":
				descriptografar()
			elif op == "3":
				nova_chave()
			else:
				print("Opção inválida.")
				
	# Trata o encerramento pelo teclado
	#==================================
	except KeyboardInterrupt:
		print("\nObrigado por usar o {nome_prog} v{ver}!")

# Inicializando Programa
# ======================
if __name__ == "__main__":
    main()
