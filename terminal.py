import os
import platform
import socket
import webbrowser
import speech_recognition as sr
import urllib.request
import urllib.parse
from colorama import Fore, Style, init
import psutil
import time
import threading
import sys

# Inicializa as cores
init(autoreset=True)

# --- CONFIGURAÇÕES ---
NOME_IA = "VoidSeek"
MODO_VOZ = False
is_thinking = False

# --- ARTE INICIAL (ESTILO CLAUDE CODE) ---
BANNER_INICIAL = f"""
{Fore.RED}Welcome to Terminal {NOME_IA} v2.1.14
{Fore.WHITE}............................................................
{Fore.WHITE}    *                                  {Fore.WHITE}█▀▀▀▀█
{Fore.WHITE}        ███████                 *      {Fore.WHITE}█    █▀▀▀▀█
{Fore.WHITE}    █████████████                      {Fore.WHITE}█    █    █
{Fore.WHITE}  *                       ██████       {Fore.WHITE}▀▀▀▀▀█    █
{Fore.WHITE}                          ██████████        {Fore.WHITE}▀▀▀▀▀▀  *
{Fore.RED}      ▄██████▄                  *
{Fore.RED}    ███▄██▄███▄██                      *
{Fore.RED}      ▀██████▀
{Fore.RED}      ▄▀  ▀▄
{Fore.WHITE}............................................................
{Fore.WHITE}Logged in as admin@local.machine
{Fore.GREEN}Login successful. Press Enter to start or type a command...
{Fore.GREEN}(Try typing 'neofetch' or '/voz')
"""

# --- ARTES ASCII PARA O NEOFETCH ---
LOGOS = {
    "windows": [
        f"{Fore.CYAN}                                ..,",
        f"{Fore.CYAN}                    ....,,:;+ccllll",
        f"{Fore.CYAN}      ...,,+:;  cllllllllllllllllll",
        f"{Fore.CYAN}    ,cclllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    ",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    llllllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}    `cclllllllllll  lllllllllllllllllll",
        f"{Fore.CYAN}           `' \\*::  :ccllllllllllllllll",
        f"{Fore.CYAN}                           ````''*::cll"
    ],
    "arch": [
        f"{Fore.CYAN}                   -`",
        f"{Fore.CYAN}                  .o+`",
        f"{Fore.CYAN}                 `ooo/",
        f"{Fore.CYAN}                `+oooo:",
        f"{Fore.CYAN}               `+oooooo:",
        f"{Fore.CYAN}               -+oooooo+:",
        f"{Fore.CYAN}             `/:-:++oooo+:",
        f"{Fore.CYAN}            `/++++/+++++++:",
        f"{Fore.CYAN}           `/++++++++++++++:",
        f"{Fore.CYAN}          `/+++ooooooooooooo/`",
        f"{Fore.CYAN}         ./ooosssso++osssssso+`",
        f"{Fore.CYAN}        .oossssso-````/ossssss+`",
        f"{Fore.CYAN}       -osssssso.      :ssssssso.",
        f"{Fore.CYAN}      :osssssss/        osssso+++.",
        f"{Fore.CYAN}     /ossssssss/        +ssssooo/-",
        f"{Fore.CYAN}   `/ossssso+/:-        -:/+osssso+-",
        f"{Fore.CYAN}  `+sso+:-`                 `.-/+oso:"
    ],
    "ubuntu": [
        f"{Fore.RED}            .-/+oossssoo+/-.",
        f"{Fore.RED}        `:+ssssssssssssssssss+:`",
        f"{Fore.RED}      -+ssssssssssssssssssyyssss+-",
        f"{Fore.RED}    .ossssssssssssssssssdMMMNysssso.",
        f"{Fore.RED}   /ssssssssssshdmmNNmmyNMMMMhssssss/",
        f"{Fore.RED}  +ssssssssshmydMMMMMMMNddddyssssssss+",
        f"{Fore.RED} /sssssssshNMMMyhhyyyyhmNMMMNhssssssss/",
        f"{Fore.RED} .ssssssssdMMMNhsssssssssshNMMMdssssssss.",
        f"{Fore.RED} +sssssssNMMMysssssssssssssdMMMNysssssss+",
        f"{Fore.RED} ysssssssNMMMysssssssssssssdMMMNysssssssy",
        f"{Fore.RED} +sssssssNMMMysssssssssssssdMMMNysssssss+",
        f"{Fore.RED} .ssssssssdMMMNhsssssssssshNMMMdssssssss.",
        f"{Fore.RED} /sssssssshNMMMyhhyyyyhdNMMMNhssssssss/",
        f"{Fore.RED}  +sssssssssdmydMMMMMMMMddddyssssssss+",
        f"{Fore.RED}   /ssssssssssshdmmNNmmyNMMMMhssssss/",
        f"{Fore.RED}    .ossssssssssssssssssdMMMNysssso.",
        f"{Fore.RED}      -+sssssssssssssssssyyyssss+-"
    ]
}

# --- DICIONÁRIO EXPANDIDO DE PROGRAMAS DO WINDOWS ---
ATALHOS_SISTEMA = {
    "chrome": "start chrome",
    "chome": "start chrome",
    "google": "start chrome",
    "edge": "start msedge",
    "firefox": "start firefox",
    "opera": "start launcher",
    "word": "start winword",
    "excel": "start excel",
    "powerpoint": "start powerpnt",
    "power point": "start powerpnt",
    "bloco de notas": "notepad",
    "notepad": "notepad",
    "calculadora": "calc",
    "paint": "mspaint",
    "discord": "start discord://",
    "spotify": "start spotify",
    "youtube": "start chrome https://youtube.com",
    "whatsapp": "start whatsapp:",
    "telegram": "start telegram",
    "painel de controle": "control",
    "configurações": "start ms-settings:",
    "gerenciador de tarefas": "taskmgr",
    "cmd": "start cmd",
    "terminal": "start cmd",
    "explorador de arquivos": "explorer",
    "pasta": "explorer"
}

def limpar_cores(texto):
    cores = [Fore.CYAN, Fore.WHITE, Fore.RED, Fore.GREEN, Fore.BLUE, Fore.YELLOW, Fore.MAGENTA, Fore.BLACK, Style.BRIGHT, Style.NORMAL]
    for cor in cores:
        texto = texto.replace(cor, "")
    return texto

def obter_hardware_avancado():
    gpu = "Desconhecida"
    placa_mae = "Desconhecida"
    armazenamento = "Desconhecido"
    
    if platform.system() == "Windows":
        try:
            gpu_req = os.popen('wmic path win32_VideoController get name').read()
            gpu = gpu_req.split('\n')[1].strip()
            
            mb_req = os.popen('wmic baseboard get product,Manufacturer').read()
            linhas = [l for l in mb_req.split('\n') if l.strip()]
            if len(linhas) > 1:
                placa_mae = linhas[1].strip()
        except:
            pass
    
    try:
        disco = psutil.disk_usage(os.path.abspath(os.sep)) 
        armazenamento = f"{int(disco.total / (1024**3))}GB"
    except:
        pass
        
    return gpu, placa_mae, armazenamento

def mostrar_neofetch(forcar_logo=None):
    usuario = os.getlogin()
    host = socket.gethostname()
    sistema_real = f"{platform.system()} {platform.release()}"
    kernel = platform.version()
    cpu = platform.processor()
    
    try:
        mem = psutil.virtual_memory()
        ram_usada = int(mem.used / (1024 * 1024))
        ram_total = int(mem.total / (1024 * 1024))
        uptime_str = f"{int((time.time() - psutil.boot_time()) // 3600)} hours"
    except:
        ram_usada, ram_total, uptime_str = "N/A", "N/A", "N/A"

    chave_logo = forcar_logo if forcar_logo else ("windows" if "windows" in platform.system().lower() else "arch")
    arte = LOGOS.get(chave_logo, LOGOS["windows"])

    infos = [
        f"{Fore.CYAN}{Style.BRIGHT}{usuario}@{host}",
        f"{Fore.WHITE}-------------------------",
        f"{Fore.CYAN}{Style.BRIGHT}OS:{Style.NORMAL}{Fore.WHITE} {sistema_real}",
        f"{Fore.CYAN}{Style.BRIGHT}Host:{Style.NORMAL}{Fore.WHITE} {host}",
        f"{Fore.CYAN}{Style.BRIGHT}Kernel:{Style.NORMAL}{Fore.WHITE} {kernel[:30]}...",
        f"{Fore.CYAN}{Style.BRIGHT}Uptime:{Style.NORMAL}{Fore.WHITE} {uptime_str}",
        f"{Fore.CYAN}{Style.BRIGHT}Shell:{Style.NORMAL}{Fore.WHITE} {NOME_IA}-Bash 1.0",
        f"{Fore.CYAN}{Style.BRIGHT}CPU:{Style.NORMAL}{Fore.WHITE} {cpu[:40]}",
        f"{Fore.CYAN}{Style.BRIGHT}Memory:{Style.NORMAL}{Fore.WHITE} {ram_usada}MiB / {ram_total}MiB",
        f"",
        f"{Fore.BLACK}███{Fore.RED}███{Fore.GREEN}███{Fore.YELLOW}███{Fore.BLUE}███{Fore.MAGENTA}███{Fore.CYAN}███{Fore.WHITE}███"
    ]

    max_linhas = max(len(arte), len(infos))
    print("") 
    for i in range(max_linhas):
        linha_arte = arte[i] if i < len(arte) else ""
        linha_info = infos[i] if i < len(infos) else ""
        espacamento = 40 - len(limpar_cores(linha_arte))
        print(f"  {linha_arte}{' ' * (espacamento if espacamento > 0 else 2)}{linha_info}")
    print("")

def animacao_carregamento():
    frames = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    i = 0
    while is_thinking:
        sys.stdout.write(f"\r{Fore.CYAN}{frames[i]}{Style.RESET_ALL} ")
        sys.stdout.flush()
        time.sleep(0.1)
        i = (i + 1) % len(frames)
    sys.stdout.write('\r' + ' ' * 5 + '\r')

def falar_com_ia(pergunta):
    global is_thinking
    try:
        cpu = platform.processor()
        gpu, placa_mae, ssd = obter_hardware_avancado()
        try:
            ram = str(int(psutil.virtual_memory().total / (1024**3))) + "GB"
        except:
            ram = "Desconhecida"
        
        contexto = f"""Você é {NOME_IA}, uma assistente de terminal eficiente e natural. 
        Dados do PC do usuário (use apenas se solicitado): SO: {platform.system()}, Placa-mãe: {placa_mae}, CPU: {cpu}, GPU: {gpu}, RAM: {ram}, Armazenamento: {ssd}. 
        REGRAS: 
        1. Responda perguntas normais de forma natural e amigável.
        2. Não repita que você é uma IA ou o seu nome a menos que perguntem.
        3. Se o usuário perguntar se o PC é bom ou pedir análise de hardware, faça uma análise técnica rápida e sem enrolação, citando as peças."""
        
        prompt_seguro = urllib.parse.quote(pergunta)
        sys_prompt = urllib.parse.quote(contexto)
        url = f"https://text.pollinations.ai/prompt/{prompt_seguro}?system={sys_prompt}"
        
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        
        is_thinking = True
        thread_animacao = threading.Thread(target=animacao_carregamento)
        thread_animacao.start()
        
        with urllib.request.urlopen(req, timeout=20) as response:
            resposta = response.read().decode('utf-8')
            
        is_thinking = False
        thread_animacao.join()
        
        return resposta
    except Exception as e:
        is_thinking = False
        return f"{Fore.RED}[ERRO] Conexão lenta. O servidor falhou na resposta."

def executar_comando(comando):
    cmd = comando.lower().strip()
    
    if cmd == "neofetch":
        mostrar_neofetch()
        return ""
    elif cmd in ["/arch", "/windows", "/ubuntu"]:
        mostrar_neofetch(cmd.replace("/", ""))
        return ""
        
    if cmd.startswith("abrir ") or cmd.startswith("abra "):
        alvo = cmd.replace("abrir o ", "").replace("abrir a ", "").replace("abrir ", "")
        alvo = alvo.replace("abra o ", "").replace("abra a ", "").replace("abra ", "").strip()
        
        if not alvo:
            return "Especificar alvo."

        if alvo in ATALHOS_SISTEMA:
            comando_real = ATALHOS_SISTEMA[alvo]
            os.system(comando_real)
            return f"Processo '{alvo}' disparado."
        else:
            try:
                 if "." in alvo and " " not in alvo:
                     webbrowser.open(f"https://{alvo}")
                     return f"Roteando tráfego para {alvo}..."
                 else:
                     executavel = alvo.replace(" ", "")
                     os.system(f"start {executavel} >nul 2>&1")
                     return f"Sinal genérico enviado para '{executavel}'. (Se não abriu, o Windows não reconhece)."
            except:
                 return f"Tentativa de iniciar '{alvo}' falhou."

    return falar_com_ia(comando)

def capturar_voz():
    rec = sr.Recognizer()
    with sr.Microphone() as source:
        rec.adjust_for_ambient_noise(source, duration=0.3)
        try:
            print(f"{Fore.BLACK}{Style.BRIGHT}[Microfone Aberto...]")
            audio = rec.listen(source, timeout=4, phrase_time_limit=4)
            texto = rec.recognize_google(audio, language='pt-BR').lower()
            
            if NOME_IA.lower() in texto:
                return texto.split(NOME_IA.lower())[-1].strip()
        except:
            pass
    return None

# --- INICIALIZAÇÃO ---
os.system('cls' if os.name == 'nt' else 'clear')
print(BANNER_INICIAL)

# --- LOOP PRINCIPAL COM PROTEÇÃO ANTI-CRASH ---
try:
    while True:
        if MODO_VOZ:
            ordem = capturar_voz()
            if ordem:
                # LISTA DE PALAVRAS PARA CORTAR A VOZ IMEDIATAMENTE
                palavras_desligar = ["modo texto", "/texto", "parar", "encerrar", "para de ouvir", "desativar"]
                
                # Checa se alguma das palavras está no que você falou
                if any(p in ordem for p in palavras_desligar):
                    MODO_VOZ = False
                    # Apaga a linha e avisa sem mandar pra IA
                    print(f"{Fore.YELLOW}>> Microfone interceptado e desligado. Retornando ao terminal TTY.")
                else:
                    print(f"{Fore.GREEN}Você (Voz): {Fore.WHITE}{ordem}")
                    resp = executar_comando(ordem)
                    if resp: print(f"{Fore.CYAN}{NOME_IA} > {Fore.WHITE}{resp}\n")
        else:
            entrada = input(f"{Fore.RED}root@terminal:~# {Fore.WHITE}")
            
            if entrada.lower() == "/voz" or entrada.lower() == "/falar":
                MODO_VOZ = True
                print(f"{Fore.YELLOW}>> Escuta ativada. Diga '{NOME_IA.lower()}' antes do comando...")
            elif entrada.lower() in ["exit", "sair", "clear"]:
                print(f"\n{Fore.RED}[!] Encerrando conexão remota...{Style.RESET_ALL}")
                break
            elif entrada == "":
                pass
            else:
                resp = executar_comando(entrada)
                if resp: print(f"{Fore.CYAN}{NOME_IA} > {Fore.WHITE}{resp}\n")

# CAPTURA O CTRL+C PARA UMA SAÍDA BONITA
except KeyboardInterrupt:
    print(f"\n\n{Fore.RED}>> Interrupção forçada (Ctrl+C) detectada.")
    print(f"{Fore.RED}>> Desconectando o núcleo {NOME_IA} e limpando logs... Adeus.{Style.RESET_ALL}\n")
    sys.exit(0)