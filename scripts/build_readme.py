#!/usr/bin/env python3
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[1]
MODEL = "VEED Fabric 2.0"
CATEGORIES = {
    "ugc-product-ads": "UGC product ads",
    "founder-brand-updates": "Founder and brand updates",
    "lessons-explainers": "Lessons and explainers",
    "storytelling-character-monologue": "Storytelling and character monologue",
    "mascots-puppets-illustrated": "Mascots, puppets and illustrated characters",
    "music-lyric-talk": "Music and lyric talk",
    "greetings-personal-messages": "Greetings and personal messages",
    "news-sport-event-hosts": "News, sport and event hosts",
    "multilingual": "Multilingual",
}
WORDS_PER_SECOND = 2.4

PAGE_URL = "https://freebeat.ai/veed-fabric-2-ai-video-generator"
REPO = "https://github.com/freebeatfit/awesome-veed-fabric-2-prompts"
SISTER = "https://github.com/freebeatfit/awesome-heygen-video-prompts"
SOURCE_LINKS = {
    "fal": "https://fal.ai/models/veed/fabric-2.0",
    "fal OpenAPI": "https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=veed/fabric-2.0",
    "VEED": "https://www.veed.io/newsroom/fabric-2-0-is-live",
    "Hedra": "https://www.hedra.com/models/video/veed/fabric-20",
    "Segmind": "https://www.segmind.com/models/veed-fabric-2.0",
}
LANGS = ["en", "pt", "es", "ja", "ko", "de", "fr", "hi", "zh-CN"]
README_NAMES = {"en": "README.md", **{x: f"README.{x}.md" for x in LANGS[1:]}}
LANGUAGE_NAMES = {
    "en": "English", "pt": "Português", "es": "Español", "ja": "日本語",
    "ko": "한국어", "de": "Deutsch", "fr": "Français", "hi": "हिन्दी", "zh-CN": "简体中文",
}

BASE = {
    "en": {"title":"Awesome VEED Fabric 2.0 Prompts","sister":"Sister repo · talking-video prompts","count":"{count} ready-to-use talking-video recipes","button":"Make a lip-sync video","tool":"Freebeat links open the VEED Fabric 2.0 page on Freebeat: add your photo and your recording there. The generator on that page names the model it is running.","lead":"One photo and one recording make a talking video in a single take, with up to 5 minutes of audio and up to 2K resolution. fal 720p costs $0.10 per second.","how":"How it works","steps":["Make the portrait with the portrait prompt.","Make the voice with the script and voice direction.","Give both the portrait and the recording to Fabric 2.0."],"comparison":"README vs. one-click on Freebeat","readme":"README recipes","one_click":"Freebeat one-click","readme_value":"Bring one photo and one recording to Fabric 2.0.","one_click_value":"Open Freebeat's lip-sync video tool from one button.","prices":"Prices","provider":"Provider","p720":"720p","p1080":"1080p","p2k":"2K","contents":"Contents","install":"Install as a skill","install_text":"Clone this repository into the skill directory used by your coding assistant.","claude":"Claude Code","codex":"Codex","add":"Add a recipe","add_text":"Open an issue in","credits":"Credits","source_image":"Source image","source_audio":"Source audio","watch":"Watch video","portrait":"Portrait prompt","script":"Script","voice":"Voice direction","english":"English translation","measured":"measured","about":"about","try":"Try in Freebeat"},
    "pt": {"title":"Awesome VEED Fabric 2.0: prompts e receitas","sister":"Repositório irmão · prompts de vídeo falado","count":"{count} receitas de vídeo falado prontas para usar","button":"Criar vídeo com lip sync","tool":"Os links do Freebeat abrem a página do VEED Fabric 2.0 no Freebeat: adicione lá a sua foto e a sua gravação. O gerador da página mostra qual modelo está em uso.","lead":"Uma foto e uma gravação geram um vídeo falado em uma tomada, com até 5 minutos de áudio e até 2K. O fal cobra US$ 0,10 por segundo em 720p.","how":"Como funciona","steps":["Crie o retrato com o prompt do retrato.","Crie a voz com o roteiro e a direção da voz.","Entregue o retrato e a gravação ao Fabric 2.0."],"comparison":"README vs. um clique no Freebeat","readme":"Receitas do README","one_click":"Um clique no Freebeat","readme_value":"Leve uma foto e uma gravação ao Fabric 2.0.","one_click_value":"Abra a ferramenta de lip sync do Freebeat com um botão.","prices":"Preços","provider":"Provedor","p720":"720p","p1080":"1080p","p2k":"2K","contents":"Conteúdo","install":"Instalar como skill","install_text":"Clone este repositório no diretório de skills usado pelo seu assistente de código.","claude":"Claude Code","codex":"Codex","add":"Adicionar uma receita","add_text":"Abra uma issue em","credits":"Créditos","source_image":"Imagem de origem","source_audio":"Áudio de origem","watch":"Assistir ao vídeo","portrait":"Prompt do retrato","script":"Roteiro","voice":"Direção da voz","english":"Tradução em inglês","measured":"medido","about":"cerca de","try":"Testar no Freebeat"},
    "es": {"title":"Awesome VEED Fabric 2.0: prompts y recetas","sister":"Repositorio hermano · prompts de vídeo hablado","count":"{count} recetas de vídeo hablado listas para usar","button":"Crear vídeo con lip sync","tool":"Los enlaces de Freebeat abren la página de VEED Fabric 2.0 en Freebeat: añade allí tu foto y tu grabación. El generador de la página indica qué modelo se está usando.","lead":"Una foto y una grabación crean un vídeo hablado en una sola toma, con hasta 5 minutos de audio y hasta 2K. fal cobra 0,10 USD por segundo en 720p.","how":"Cómo funciona","steps":["Crea el retrato con el prompt del retrato.","Crea la voz con el guion y la dirección de voz.","Entrega el retrato y la grabación a Fabric 2.0."],"comparison":"README frente a un clic en Freebeat","readme":"Recetas del README","one_click":"Un clic en Freebeat","readme_value":"Lleva una foto y una grabación a Fabric 2.0.","one_click_value":"Abre la herramienta de lip sync de Freebeat con un botón.","prices":"Precios","provider":"Proveedor","p720":"720p","p1080":"1080p","p2k":"2K","contents":"Contenido","install":"Instalar como skill","install_text":"Clona este repositorio en el directorio de skills de tu asistente de código.","claude":"Claude Code","codex":"Codex","add":"Añadir una receta","add_text":"Abre una incidencia en","credits":"Créditos","source_image":"Imagen de origen","source_audio":"Audio de origen","watch":"Ver vídeo","portrait":"Prompt del retrato","script":"Guion","voice":"Dirección de voz","english":"Traducción al inglés","measured":"medido","about":"aprox.","try":"Probar en Freebeat"},
    "ja": {"title":"Awesome VEED Fabric 2.0 プロンプト集","sister":"姉妹リポジトリ · 話す動画のプロンプト","count":"すぐ使える話す動画のレシピ{count}件","button":"リップシンク動画を作る","tool":"FreebeatのリンクはFreebeatのVEED Fabric 2.0ページを開きます。そこで写真と録音を追加できます。使用中のモデル名はページの生成フォームに表示されます。","lead":"1枚の写真と1つの録音から、1回の生成で話す動画を作れます。音声は最長5分、解像度は最大2Kです。falの720pは1秒0.10ドルです。","how":"仕組み","steps":["ポートレートプロンプトで画像を作ります。","台本と音声指示で声を作ります。","画像と録音をFabric 2.0に渡します。"],"comparison":"READMEとFreebeatのワンクリック","readme":"READMEのレシピ","one_click":"Freebeatのワンクリック","readme_value":"写真と録音をFabric 2.0に渡します。","one_click_value":"ボタン1つでFreebeatのツールを開きます。","prices":"料金","provider":"プロバイダー","p720":"720p","p1080":"1080p","p2k":"2K","contents":"目次","install":"スキルとしてインストール","install_text":"このリポジトリをコードアシスタントのskillsディレクトリにクローンします。","claude":"Claude Code","codex":"Codex","add":"レシピを追加","add_text":"次のリポジトリでIssueを開きます","credits":"クレジット","source_image":"元画像","source_audio":"元音声","watch":"動画を見る","portrait":"ポートレートプロンプト","script":"台本","voice":"音声指示","english":"英語訳","measured":"実測","about":"約","try":"Freebeatで試す"},
    "ko": {"title":"Awesome VEED Fabric 2.0 프롬프트 모음","sister":"자매 저장소 · 말하는 영상 프롬프트","count":"바로 쓰는 말하는 영상 레시피 {count}개","button":"립싱크 영상 만들기","tool":"Freebeat 링크는 Freebeat의 VEED Fabric 2.0 페이지를 엽니다. 그곳에서 사진과 녹음을 추가하세요. 현재 사용 중인 모델은 페이지의 생성 도구에 표시됩니다.","lead":"사진 한 장과 녹음 하나로 한 번에 말하는 영상을 만들 수 있습니다. 오디오는 최대 5분, 해상도는 최대 2K입니다. fal 720p는 초당 0.10달러입니다.","how":"작동 방식","steps":["인물 프롬프트로 초상화를 만듭니다.","스크립트와 음성 지시로 목소리를 만듭니다.","초상화와 녹음을 Fabric 2.0에 전달합니다."],"comparison":"README와 Freebeat 원클릭 비교","readme":"README 레시피","one_click":"Freebeat 원클릭","readme_value":"사진과 녹음을 Fabric 2.0에 전달합니다.","one_click_value":"버튼 하나로 Freebeat 도구를 엽니다.","prices":"가격","provider":"제공자","p720":"720p","p1080":"1080p","p2k":"2K","contents":"목차","install":"스킬로 설치","install_text":"이 저장소를 코드 도우미가 사용하는 skills 디렉터리에 복제합니다.","claude":"Claude Code","codex":"Codex","add":"레시피 추가","add_text":"다음 저장소에서 이슈를 엽니다","credits":"출처","source_image":"소스 이미지","source_audio":"소스 오디오","watch":"영상 보기","portrait":"인물 프롬프트","script":"스크립트","voice":"음성 지시","english":"영어 번역","measured":"측정됨","about":"약","try":"Freebeat에서 사용"},
    "de": {"title":"Awesome VEED Fabric 2.0 Prompts","sister":"Schwester-Repository · Prompts für sprechende Videos","count":"{count} fertige Rezepte für sprechende Videos","button":"Lip-Sync-Video erstellen","tool":"Freebeat-Links öffnen die Seite zu VEED Fabric 2.0 auf Freebeat. Dort fügst du dein Foto und deine Aufnahme hinzu. Der Generator auf der Seite nennt das Modell, das gerade läuft.","lead":"Ein Foto und eine Aufnahme erzeugen in einem Durchgang ein sprechendes Video, mit bis zu 5 Minuten Audio und bis zu 2K. fal kostet bei 720p 0,10 USD pro Sekunde.","how":"So funktioniert es","steps":["Erstelle das Porträt mit dem Porträt-Prompt.","Erstelle die Stimme mit Skript und Sprachanweisung.","Gib Porträt und Aufnahme an Fabric 2.0."],"comparison":"README im Vergleich zu einem Klick in Freebeat","readme":"README-Rezepte","one_click":"Ein Klick in Freebeat","readme_value":"Ein Foto und eine Aufnahme an Fabric 2.0 übergeben.","one_click_value":"Freebeats Lip-Sync-Tool mit einem Klick öffnen.","prices":"Preise","provider":"Anbieter","p720":"720p","p1080":"1080p","p2k":"2K","contents":"Inhalt","install":"Als Skill installieren","install_text":"Klonen Sie dieses Repository in das Skills-Verzeichnis Ihres Code-Assistenten.","claude":"Claude Code","codex":"Codex","add":"Rezept hinzufügen","add_text":"Öffnen Sie ein Issue in","credits":"Quellen","source_image":"Quellbild","source_audio":"Quellaudio","watch":"Video ansehen","portrait":"Porträt-Prompt","script":"Skript","voice":"Sprachanweisung","english":"Englische Übersetzung","measured":"gemessen","about":"etwa","try":"In Freebeat testen"},
    "fr": {"title":"Awesome VEED Fabric 2.0 : prompts et recettes","sister":"Dépôt associé · prompts de vidéos parlées","count":"{count} recettes de vidéos parlées prêtes à l’emploi","button":"Créer une vidéo lip sync","tool":"Les liens Freebeat ouvrent la page VEED Fabric 2.0 de Freebeat : ajoutez-y votre photo et votre enregistrement. Le générateur de la page indique le modèle utilisé.","lead":"Une photo et un enregistrement créent une vidéo parlée en une seule prise, avec jusqu’à 5 minutes d’audio et jusqu’à 2K. fal facture 0,10 USD par seconde en 720p.","how":"Fonctionnement","steps":["Créez le portrait avec le prompt du portrait.","Créez la voix avec le script et la direction vocale.","Donnez le portrait et l’enregistrement à Fabric 2.0."],"comparison":"README et clic unique dans Freebeat","readme":"Recettes du README","one_click":"Clic unique Freebeat","readme_value":"Fournir une photo et un enregistrement à Fabric 2.0.","one_click_value":"Ouvrir l’outil lip sync de Freebeat en un clic.","prices":"Tarifs","provider":"Fournisseur","p720":"720p","p1080":"1080p","p2k":"2K","contents":"Sommaire","install":"Installer comme skill","install_text":"Clonez ce dépôt dans le dossier de skills utilisé par votre assistant de code.","claude":"Claude Code","codex":"Codex","add":"Ajouter une recette","add_text":"Ouvrez une issue dans","credits":"Sources","source_image":"Image source","source_audio":"Audio source","watch":"Voir la vidéo","portrait":"Prompt du portrait","script":"Script","voice":"Direction vocale","english":"Traduction anglaise","measured":"mesuré","about":"environ","try":"Essayer dans Freebeat"},
    "hi": {"title":"Awesome VEED Fabric 2.0 प्रॉम्प्ट और रेसिपी","sister":"सिस्टर रिपॉज़िटरी · बोलते वीडियो के प्रॉम्प्ट","count":"बोलते वीडियो की {count} तैयार रेसिपी","button":"लिप-सिंक वीडियो बनाएं","tool":"Freebeat लिंक Freebeat का VEED Fabric 2.0 पेज खोलते हैं। वहां अपनी फोटो और रिकॉर्डिंग जोड़ें। अभी कौन सा मॉडल चल रहा है, यह पेज के जनरेटर पर लिखा होता है।","lead":"एक फोटो और एक रिकॉर्डिंग से एक ही टेक में बोलता हुआ वीडियो बनता है। ऑडियो 5 मिनट तक और रिज़ॉल्यूशन 2K तक है। fal 720p के लिए प्रति सेकंड 0.10 डॉलर लेता है।","how":"यह कैसे काम करता है","steps":["पोर्ट्रेट प्रॉम्प्ट से पोर्ट्रेट बनाएं।","स्क्रिप्ट और आवाज़ निर्देश से आवाज़ बनाएं।","पोर्ट्रेट और रिकॉर्डिंग Fabric 2.0 को दें।"],"comparison":"README बनाम Freebeat वन-क्लिक","readme":"README रेसिपी","one_click":"Freebeat वन-क्लिक","readme_value":"एक फोटो और रिकॉर्डिंग Fabric 2.0 को दें।","one_click_value":"एक बटन से Freebeat टूल खोलें।","prices":"कीमतें","provider":"प्रदाता","p720":"720p","p1080":"1080p","p2k":"2K","contents":"विषय सूची","install":"स्किल के रूप में इंस्टॉल करें","install_text":"इस रिपॉज़िटरी को अपने कोड असिस्टेंट के skills फ़ोल्डर में क्लोन करें।","claude":"Claude Code","codex":"Codex","add":"रेसिपी जोड़ें","add_text":"इस रिपॉज़िटरी में इश्यू खोलें","credits":"स्रोत","source_image":"स्रोत इमेज","source_audio":"स्रोत ऑडियो","watch":"वीडियो देखें","portrait":"पोर्ट्रेट प्रॉम्प्ट","script":"स्क्रिप्ट","voice":"आवाज़ निर्देश","english":"अंग्रेज़ी अनुवाद","measured":"मापा गया","about":"लगभग","try":"Freebeat में आज़माएं"},
    "zh-CN": {"title":"Awesome VEED Fabric 2.0 提示词","sister":"姊妹仓库 · 说话视频提示词","count":"{count} 条拿来就用的说话视频配方","button":"制作口型同步视频","tool":"Freebeat 链接打开 Freebeat 的 VEED Fabric 2.0 页面，在那里加上照片和录音即可。页面上的生成器会写明当前运行的模型。","lead":"一张照片和一段录音即可一次生成说话视频，录音最长 5 分钟，最高支持 2K。fal 的 720p 价格是每秒 0.10 美元。","how":"工作方式","steps":["用肖像提示词制作肖像。","用脚本和声音指导制作声音。","把肖像和录音交给 Fabric 2.0。"],"comparison":"README 与 Freebeat 一键操作","readme":"README 配方","one_click":"Freebeat 一键操作","readme_value":"把一张照片和一段录音交给 Fabric 2.0。","one_click_value":"点击一个按钮打开 Freebeat 工具。","prices":"价格","provider":"服务商","p720":"720p","p1080":"1080p","p2k":"2K","contents":"目录","install":"作为技能安装","install_text":"把此仓库克隆到代码助手使用的 skills 目录。","claude":"Claude Code","codex":"Codex","add":"添加配方","add_text":"在此仓库中打开 issue","credits":"来源","source_image":"源图像","source_audio":"源音频","watch":"观看视频","portrait":"肖像提示词","script":"脚本","voice":"声音指导","english":"英文翻译","measured":"实测","about":"约","try":"在 Freebeat 中试用"},
}
CATEGORIES_LOCALIZED = {
    "en": {"ugc-product-ads":"UGC product ads","founder-brand-updates":"Founder and brand updates","lessons-explainers":"Lessons and explainers","storytelling-character-monologue":"Storytelling and character monologue","mascots-puppets-illustrated":"Mascots, puppets and illustrated characters","music-lyric-talk":"Music and lyric talk","greetings-personal-messages":"Greetings and personal messages","news-sport-event-hosts":"News, sport and event hosts","multilingual":"Multilingual"},
    "pt": {"ugc-product-ads":"Anúncios UGC de produtos","founder-brand-updates":"Atualizações do fundador e da marca","lessons-explainers":"Aulas e explicações","storytelling-character-monologue":"Histórias e monólogos de personagens","mascots-puppets-illustrated":"Mascotes, fantoches e personagens ilustrados","music-lyric-talk":"Conversas sobre música e letras","greetings-personal-messages":"Saudações e mensagens pessoais","news-sport-event-hosts":"Apresentadores de notícias, esporte e eventos","multilingual":"Multilíngue"},
    "es": {"ugc-product-ads":"Anuncios UGC de productos","founder-brand-updates":"Novedades del fundador y la marca","lessons-explainers":"Lecciones y explicaciones","storytelling-character-monologue":"Historias y monólogos de personajes","mascots-puppets-illustrated":"Mascotas, títeres y personajes ilustrados","music-lyric-talk":"Conversaciones sobre música y letras","greetings-personal-messages":"Saludos y mensajes personales","news-sport-event-hosts":"Presentadores de noticias, deporte y eventos","multilingual":"Multilingüe"},
    "ja": {"ugc-product-ads":"UGC商品広告","founder-brand-updates":"創業者とブランドの最新情報","lessons-explainers":"レッスンと解説","storytelling-character-monologue":"物語とキャラクターのモノローグ","mascots-puppets-illustrated":"マスコット、パペット、イラストキャラクター","music-lyric-talk":"音楽と歌詞のトーク","greetings-personal-messages":"挨拶と個人的なメッセージ","news-sport-event-hosts":"ニュース、スポーツ、イベントの司会","multilingual":"多言語"},
    "ko": {"ugc-product-ads":"UGC 제품 광고","founder-brand-updates":"창업자와 브랜드 업데이트","lessons-explainers":"레슨과 설명","storytelling-character-monologue":"스토리텔링과 캐릭터 독백","mascots-puppets-illustrated":"마스코트, 퍼펫, 일러스트 캐릭터","music-lyric-talk":"음악과 가사 이야기","greetings-personal-messages":"인사와 개인 메시지","news-sport-event-hosts":"뉴스, 스포츠, 이벤트 진행자","multilingual":"다국어"},
    "de": {"ugc-product-ads":"UGC-Produktanzeigen","founder-brand-updates":"Updates von Gründer und Marke","lessons-explainers":"Lektionen und Erklärungen","storytelling-character-monologue":"Geschichten und Figurenmonologe","mascots-puppets-illustrated":"Maskottchen, Puppen und illustrierte Figuren","music-lyric-talk":"Musik- und Liedtextgespräche","greetings-personal-messages":"Grüße und persönliche Nachrichten","news-sport-event-hosts":"Nachrichten-, Sport- und Event-Moderation","multilingual":"Mehrsprachig"},
    "fr": {"ugc-product-ads":"Publicités produit UGC","founder-brand-updates":"Actualités du fondateur et de la marque","lessons-explainers":"Leçons et explications","storytelling-character-monologue":"Histoires et monologues de personnages","mascots-puppets-illustrated":"Mascottes, marionnettes et personnages illustrés","music-lyric-talk":"Paroles et conversations musicales","greetings-personal-messages":"Salutations et messages personnels","news-sport-event-hosts":"Présentateurs d’actualité, de sport et d’événements","multilingual":"Multilingue"},
    "hi": {"ugc-product-ads":"UGC उत्पाद विज्ञापन","founder-brand-updates":"संस्थापक और ब्रांड अपडेट","lessons-explainers":"पाठ और व्याख्याएं","storytelling-character-monologue":"कहानियां और पात्रों के मोनोलॉग","mascots-puppets-illustrated":"मस्कॉट, कठपुतलियां और चित्रित पात्र","music-lyric-talk":"संगीत और गीत पर बातचीत","greetings-personal-messages":"अभिवादन और निजी संदेश","news-sport-event-hosts":"समाचार, खेल और कार्यक्रम प्रस्तुतकर्ता","multilingual":"बहुभाषी"},
    "zh-CN": {"ugc-product-ads":"UGC 产品广告","founder-brand-updates":"创始人与品牌动态","lessons-explainers":"课程与讲解","storytelling-character-monologue":"故事与角色独白","mascots-puppets-illustrated":"吉祥物、木偶与插画角色","music-lyric-talk":"音乐与歌词分享","greetings-personal-messages":"问候与个人消息","news-sport-event-hosts":"新闻、体育与活动主持","multilingual":"多语言"},
}


def freebeat_url(prompt_id=None):
    params = {"utm_source":"github", "utm_medium":"awesome", "utm_campaign":"veed-fabric-2"}
    if prompt_id:
        params["prompt_id"] = prompt_id
    return PAGE_URL + ("&" if "?" in PAGE_URL else "?") + urlencode(params)


def seconds_for_entry(entry):
    """Measured length of a published example's audio, otherwise an estimate from the script."""
    if entry.get("source_seconds"):
        return entry["source_seconds"]
    script = entry["script"]
    words = re.findall(r"\b[\wÀ-ÿ가-힣]+(?:['’-][\wÀ-ÿ]+)?\b", re.sub(r"[一-龥ぁ-ゔァ-ヺ]", " ", script))
    japanese = len(re.findall(r"[一-龥ぁ-ゔァ-ヺ]", script))
    return round(len(words) / WORDS_PER_SECOND + japanese / 5.5)


def freebeat_creator(entry):
    creator = html.escape(entry["creator"])
    return f'[{creator}]({entry["post_url"]})' if entry.get("post_url") else creator


def render_entry(entry, labels, prefix=""):
    duration = f"{seconds_for_entry(entry)} s"
    if entry.get("source_audio"):
        duration += f" ({labels['measured']})"
    else:
        duration = f"{labels['about']} {duration}"
    info = f"`{MODEL}` · {freebeat_creator(entry)} · `{entry['aspect_ratio']}` · `{entry['language']}`"
    if entry.get("resolution"):
        info += f" · `{html.escape(entry['resolution'])}`"
    info += f" · **{duration}** · **[{labels['try']} →]({freebeat_url(entry['id'])})**"
    links = []
    if entry.get("source_video"):
        links.append(f"[{labels['watch']}]({entry['source_video']})")
    if entry.get("source_image"):
        links.append(f"[{labels['source_image']}]({entry['source_image']})")
    if entry.get("source_audio"):
        links.append(f"[{labels['source_audio']}]({entry['source_audio']})")
    lines = [f'<a id="{entry["id"]}"></a>', f'### {html.escape(entry["title"])}', ""]
    if entry.get("source_image"):
        lines.append(f'<a href="{freebeat_url(entry["id"])}"><img src="{prefix}previews/{entry["id"]}.jpg" width="260" alt="{html.escape(entry["title"])}"></a>')
    lines.append(info)
    if links:
        lines.append(" · ".join(links))
    if entry.get("portrait_prompt"):
        lines += ["", f"**{labels['portrait']}**", "", "```text", entry["portrait_prompt"], "```"]
    script_lines = [f"**{labels['script']}**", "", "```text", entry["script"], "```"]
    if entry.get("script_en"):
        script_lines += ["", f"**{labels['english']}**", "", "```text", entry["script_en"], "```"]
    if len(re.findall(r"\b\w+\b", entry["script"], re.UNICODE)) > 90:
        script_lines = [f"<details><summary>{labels['script']}</summary>", ""] + script_lines + ["", "</details>"]
    lines += ["", *script_lines, ""]
    if entry["voice"]:
        lines += [f"**{labels['voice']}**", "", "```text", entry["voice"], "```", ""]
    return "\n".join(lines)


def language_bar(current):
    return " | ".join(f"**{name}**" if code == current else f"[{name}]({README_NAMES[code]})" for code, name in LANGUAGE_NAMES.items())


def price_table(labels):
    return "\n".join([f"| {labels['provider']} | {labels['p720']} | {labels['p1080']} | {labels['p2k']} |", "| --- | ---: | ---: | ---: |", "| fal | $0.10 / s | — | — |", "| Hedra | $0.10 / s | $0.15 / s | $0.25 / s |"])


def render_readme(lang, entries, prefix=""):
    labels = {**BASE[lang], "category": CATEGORIES_LOCALIZED[lang]}
    lines = [language_bar(lang), "", f"# {labels['title']}", "", f"> {labels['sister']} → **[{SISTER.rsplit('/', 1)[-1]}]({SISTER})**", ""]
    hero_entries = [e for e in entries if e.get("source_image")]
    if hero_entries:
        hero = " ".join(f'<a href="{freebeat_url(e["id"])}"><img src="{prefix}previews/{e["id"]}.jpg" width="220" alt="{html.escape(e["title"])}"></a>' for e in hero_entries)
        lines += [f'<p align="center">{hero}</p>', ""]
    lines += [f"**{labels['count'].format(count=len(entries))}**", "", f"**[{labels['button']} →]({freebeat_url()})**", "", labels["tool"], "", labels["lead"], "", f"## {labels['how']}", ""]
    lines += [f"{index}. {step}" for index, step in enumerate(labels["steps"], 1)]
    lines += ["", f"## {labels['comparison']}", "", f"| {labels['readme']} | {labels['one_click']} |", "| --- | --- |", f"| {labels['readme_value']} | {labels['one_click_value']} |", "", f"## {labels['prices']}", "", price_table(labels), "", f"## {labels['contents']}", ""]
    for category in CATEGORIES:
        group = [e for e in entries if e["category"] == category]
        lines.append(f"- [{labels['category'][category]}](#{category}) ({len(group)})")
    lines.append("")
    for category in CATEGORIES:
        group = [e for e in entries if e["category"] == category]
        lines += [f'<a id="{category}"></a>', f"## {labels['category'][category]}", ""]
        for entry in group:
            lines.append(render_entry(entry, labels, prefix))
    lines += [f"## {labels['install']}", "", labels["install_text"], "", f"**{labels['claude']}**", "", "```sh", f"git clone {REPO} ~/.claude/skills/veed-fabric-2-prompts", "```", "", f"**{labels['codex']}**", "", "```sh", f"git clone {REPO} ~/.agents/skills/veed-fabric-2-prompts", "```", "", f"## {labels['add']}", "", f"{labels['add_text']} [{REPO}]({REPO}/issues/new?template=add-a-prompt.yml).", "", f"## {labels['credits']}", "", " · ".join(f"[{name}]({url})" for name, url in SOURCE_LINKS.items()), ""]
    return "\n".join(lines)


def prompt_text(entry):
    parts = (("Portrait prompt", entry["portrait_prompt"]), ("Script", entry["script"]), ("Voice direction", entry["voice"]))
    return "\n\n".join(f"{name}:\n{text}" for name, text in parts if text) + "\n"


def generated_files(entries):
    pages = {ROOT / README_NAMES[lang]: render_readme(lang, entries) for lang in LANGS}
    for category, title in CATEGORIES.items():
        group = [e for e in entries if e["category"] == category]
        pages[ROOT / "prompts" / f"{category}.md"] = f"# {title}\n\n" + "\n".join(render_entry(e, {**BASE["en"], "category": CATEGORIES_LOCALIZED["en"]}, "../") for e in group) + "\n"
    prompt_dir = ROOT / "data" / "prompts"
    prompts = {prompt_dir / f"{e['id']}.txt": prompt_text(e) for e in entries}
    return pages, prompts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    entries = json.loads((ROOT / "data/prompts.json").read_text(encoding="utf-8"))
    pages, prompts = generated_files(entries)
    files = {**pages, **prompts}
    if args.check:
        for path, content in files.items():
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"out of date: {path}")
        stale = set((ROOT / "data/prompts").glob("*.txt")) - set(prompts)
        if stale:
            raise SystemExit(f"stale generated file: {sorted(stale)[0]}")
        return
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    stale = set((ROOT / "data/prompts").glob("*.txt")) - set(prompts)
    for path in stale:
        path.unlink()
    print(f"Wrote {len(pages)} markdown files and {len(prompts)} prompt files for {len(entries)} recipes")


if __name__ == "__main__":
    main()
