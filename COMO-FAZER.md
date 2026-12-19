# Projeto Pendrive da Roça

Baixar músicas (MP3) e videoclipes (MP4) do YouTube para tocar na central
multimídia do carro via pendrive, sem depender de internet.

## Ferramentas (já instaladas)

| Ferramenta | Versão | Para que serve |
|---|---|---|
| yt-dlp | 2026.12.12 | Baixa vídeo/áudio do YouTube (sucessor do youtube-dl) |
| ffmpeg | 9.1 | Converte para MP3 e junta vídeo+áudio em MP4 |
| deno | 2.9.9 | Runtime JS que o yt-dlp usa p/ decodificar o YouTube |
| Python | 3.12 | O yt-dlp roda em cima dele |

## Estrutura do projeto

```
musicas/
├── COMO-FAZER.md          <- este arquivo
├── baixar-musicas.bat     <- baixa TODAS as listas em MP3 (duplo clique)
├── baixar-videos.bat      <- baixa todos os videos em MP4 (duplo clique)
├── listas/                <- uma lista .txt por genero (1 item por linha)
│   ├── sertanejo-universitario.txt   sertanejo-modao.txt   sertanejo-raiz.txt
│   ├── pagode.txt   pagode-antigo.txt   samba.txt
│   ├── funk.txt     funk-antigo.txt     funknejo.txt      trapnejo.txt
│   ├── forro.txt    piseiro.txt         arrocha.txt       brega.txt    tecnobrega.txt
│   ├── gospel.txt   internacional.txt   pop-br.txt        reggaeton.txt
│   ├── axe.txt      rock-br.txt         rock-int.txt      rap.txt
│   ├── flashback.txt   mpb.txt    country.txt    eletronica.txt
│   ├── romantica.txt   reggae.txt   freestyle.txt
│   ├── videos-<genero>.txt      <- videoclipes de cada genero
│   │                              (videos-infantil.txt = desenhos)
│   └── lanc-2026-<genero>.txt   <- so os lancamentos de 2026
├── mp3/<genero>/<artista>/      <- MP3 separados por genero e artista
│   │                              ex: mp3/forro/Wesley Safadao/
│   └── <genero>/00-Lancamentos-2026/<artista>/   <- so o que lancou em 2026
│                                  (pasta "00-" aparece primeiro na ordem)
└── videos/<genero>/<artista>/   <- MP4 espelhando os mesmos generos
    └── <genero>/00-Lancamentos-2026/<artista>/   ex: videos/forro/Wesley Safadao/
                                                 videos/infantil/Galinha Pintadinha/
```

Generos de MP3 (30): sertanejo-universitario, sertanejo-modao (romanticas
80/90/2000), sertanejo-raiz (viola/caipira), pagode, pagode-antigo, samba,
funk, funk-antigo (Furacao 2000 / bailes anos 90), funknejo (funk x
sertanejo), trapnejo, forro (pe-de-serra/tradicional), piseiro, arrocha,
brega, tecnobrega, gospel, internacional, pop-br, reggaeton, axe,
rock-br, rock-int, rap, flashback, mpb, country, eletronica, romantica,
reggae, freestyle (anos 80/90 americano).

Pastas `00-Lancamentos-2026` existem dentro de: sertanejo-universitario,
forro, piseiro, funk, funknejo, pagode, gospel, internacional, pop-br,
reggaeton, arrocha e eletronica — os generos com muito lancamento novo.
As listas `lanc-2026-*.txt` sao os top dos charts de dez/2026; os
arquivos sao copiados das pastas de artista quando ja existem (sem
baixar de novo) ou baixados na hora.

As pastas de artista são criadas automaticamente a partir das listas:
o texto depois do " - " de cada linha vira o nome da pasta. Linha sem
" - " cai na pasta `_Outros`.

## Como usar

1. **Editar as listas** (`listas/*.txt`): uma música por linha, no formato
   `Nome da Musica - Artista`. O script pesquisa isso no YouTube e pega o
   1º resultado. Nomes sem acento de proposito — pesquisa igual e evita
   problema de caractere na central do carro.
2. **Rodar `baixar-musicas.bat`** (duplo clique). Baixa tudo em MP3.
   Rode de novo quando quiser: ele pula o que já existe
   (`--no-overwrites`) e continua mesmo se uma faixa falhar
   (`--ignore-errors`).
3. **Rodar `baixar-videos.bat`** para os videoclipes/desenhos/gospel.
4. **Copiar as pastas `mp3\` e `videos\` para o pendrive.**

## Formato do pendrive (o que a central mais aceita)

Pesquisa feita em dez/2026 (Pioneer, Sony, VW Play e guias de central
multimídia):

- **Pendrive formatado em FAT32** — exigência da maioria dos aparelhos
  (centrais novas tipo VW Play aceitam NTFS, mas FAT32 é o seguro).
  Atenção: FAT32 não aceita arquivo maior que 4 GB.
- **Áudio: MP3** — toca em literalmente qualquer aparelho.
- **Vídeo: MP4 (H.264 + AAC), até 720p** — o que centrais Android
  (VW Play, multimídias chinesas) e Pioneer/Sony mais novas tocam.
- **Central antiga (DVD player simples)?** Pode ser que só toque
  **AVI com codec Xvid** ou **MPEG-2** em 720x480. Se o MP4 não tocar,
  converta com ffmpeg:
  ```
  ffmpeg -i "video.mp4" -vf scale=720:480 -c:v mpeg4 -vtag xvid -q:v 5 -c:a libmp3lame -b:a 192k "video.avi"
  ```
- **Nomes de arquivo curtos** (algumas centrais antigas cortam em 32
  caracteres) e poucos níveis de pasta — por isso os arquivos ficam só
  um nível abaixo de `mp3\` e `videos\`.
- Muitos arquivos no pendrive podem deixar a navegação da central lenta —
  as pastas por gênero ajudam.

## Comandos úteis (Prompt de Comando)

Baixar UMA música em MP3:

```
yt-dlp -x --audio-format mp3 --audio-quality 0 -o "mp3\%(title)s.%(ext)s" "ytsearch1:NOME DA MUSICA ARTISTA"
```

Baixar UM vídeo em MP4 compatível com central:

```
yt-dlp -S "res:720,vcodec:h264,acodec:m4a" --merge-output-format mp4 -o "videos\%(title)s.%(ext)s" "LINK_OU_ytsearch1:BUSCA"
```

Baixar uma playlist inteira do YouTube em MP3 (cole a URL da playlist):

```
yt-dlp -x --audio-format mp3 -o "mp3\%(playlist_index)s - %(title)s.%(ext)s" "URL_DA_PLAYLIST"
```

Baixar só os que faltam: rode o .bat de novo, ele pula o que já existe.

## Problemas conhecidos

**"Sign in to confirm you're not a bot"** — o YouTube às vezes bloqueia
downloads em massa. Solução: usar os cookies do navegador onde você está
logado no YouTube. Adicione na linha do yt-dlp nos .bat:

```
--cookies-from-browser chrome
```

**"No supported JavaScript runtime"** — resolvido instalando o deno
(já instalado). Os .bat colocam ffmpeg e deno no PATH sozinhos.

**Formato estranho baixado** — a flag `--remote-components ejs:github`
(já nos .bat) deixa o yt-dlp baixar os scripts que destravam todos os
formatos do vídeo.

## Fontes das listas (rankings de dez/2026)

- Sertanejo/Pagode/Funk/Forró/Gospel/Internacional/Rap/Axé/Rock BR/
  Flashback: maistocadas.mus.br (audiência de ~7 mil rádios) e
  sertanejoplay.com (YouTube Charts Brasil)
- Retrospectiva Spotify Brasil 2026 e Billboard Brasil Hot 100
- Rock internacional / Country / Eletrônica / Românticas / Reggae /
  Infantil: maiores clássicos e hits por popularidade no YouTube

## Observação

Baixar conteúdo do YouTube viola os Termos de Serviço da plataforma;
o uso aqui é pessoal/offline. O yt-dlp é software livre e legal — o que
muda é a origem do conteúdo.
