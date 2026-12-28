"""Download the public Service Plus media listed in sp-asset-sources.json."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.request import Request, urlopen
from time import sleep
import json, re

root = Path(__file__).resolve().parent
sources = json.loads((root / 'sp-asset-sources.json').read_text())

def download(item):
    url, name = item
    if not re.fullmatch(r'sp-a-[0-9a-f]+\.(?:jpg|jpeg|png|gif|webp|svg|pdf|doc|docx)', name):
        raise ValueError('Invalid asset name')
    dest = root / name
    if dest.exists() and dest.stat().st_size:
        return
    for attempt in range(4):
        try:
            req = Request(url, headers={'User-Agent': 'ServicePlusSiteMigration/1.0'})
            with urlopen(req, timeout=60) as response:
                data = response.read()
                if not data or 'text/html' in response.headers.get('Content-Type', ''):
                    raise ValueError('Empty or HTML response')
            dest.write_bytes(data)
            return
        except Exception:
            if attempt == 3:
                raise
            sleep(2 ** attempt)

failures = []
with ThreadPoolExecutor(max_workers=8) as pool:
    jobs = {pool.submit(download, item): item[1] for item in sources.items()}
    for job in as_completed(jobs):
        try:
            job.result()
        except Exception as error:
            failures.append((jobs[job], str(error)))
if failures:
    raise SystemExit(f'Failed assets: {failures}')
print(f'Available media: {len(sources)}')


# Use clear page headings while keeping the source SEO titles intact.
import html as html_module
headings = {'king1.html': 'Кинг А', 'kod.html': 'Сейфы с кодовым замком', 'sp279.html': 'Кресло СП-279', 'mebel.html': 'Офисная мебель', 'nov02.html': 'Выбери напольную вешалку правильно', 'nov14.html': 'Кресла для рабочего места', 'isitlux.html': 'Исит Люкс', 'manager.html': 'Менеджер', 'ultra.html': 'Ультра', 'atlant.html': 'Атлант', 'katalog.html': 'Каталог', 'tsena.html': 'Распродажа', 'renome.html': 'Серия РЕНОМЕ ЛЮКС', 'opera.html': 'Опера', 'argo.html': 'Арго', 'novosti.html': 'Полезная информация', 'golf.html': 'Гольф', 'ch_jp.html': 'Материалы: ткань', 'stolica.html': 'Серия СТОЛИЦА', 'mshl.html': 'Офисные (МШЛ)', 'spring.html': 'Spring', 'era.html': 'Эра', 'leo.html': 'Лео (на полозьях)', 'bsh.html': 'Архивные (БШ)', 'metro.html': 'Metro', 'mustang.html': 'Мустанг', 'euro_neleath.html': 'Искусственная кожа', 'keys.html': 'Ключницы', 'klio.html': 'Клио', 'ep708.html': 'Кресло EP-708', 'siluet.html': 'Силуэт', 'deko.html': 'Деко', 'sho.html': 'Гардеробные (ШО)', 'tema.html': 'Серия Тема Trend', 'nov10.html': 'Преимущества кресел с крестовинами', 'ch_tk.html': 'Материалы: ткань', 'metta.html': 'METTA', 'conference.html': 'Мебель для переговорных', 'bar.html': 'Мебель для кафе', 'sam.html': 'Металлические стеллажи', 'amigo.html': 'Амиго', 'forum.html': 'Форум', 'erachair.html': 'Эра', 'nov05.html': 'Полезная информация', 'sylwia.html': 'Сильвия', 'selim.html': 'Селим', 'nov11.html': 'Комфорт и здоровье', 'map.html': 'Карта сайта', 'nov13.html': 'Как выбрать сейф', 'trend.html': 'Тренд', 'jaluzi.html': 'Жалюзи', 'astoria.html': 'Астория', 'remont.html': 'Ремонт кресел', 'pereg.html': 'Офисные перегородки', 'chairs.html': 'Стулья и кресла', 'kron.html': 'Крон', 'tk.html': 'Картотечные (ТК)', 'jocker.html': 'Джокер', 'reception.html': 'Мебель для приемных', 'tkan.html': 'Ткань', 'rio.html': 'Рио', 'nov12.html': 'Как выбрать газлифт', 'kontakts-print.html': 'Контакты (версия для печати)', 'metall.html': 'Металлические шкафы, сейфы', 'long.html': 'Лонг', 'nov03.html': 'Полезная информация', 'svet.html': 'Светильники настольные, урны', 'news.html': 'Новости', 'vesh.html': 'Вешалки для одежды, подставки для обуви', 'ep703.html': 'EP-703', 'ch696.html': 'EP-696', 'sovetnik.html': 'Серия СОВЕТНИК', 'valencia.html': 'Валенсия', 'monolux.html': 'Серия МОНО-ЛЮКС', 'minikitchen.html': 'Мини-кухни для офиса', 'nov09.html': 'Кресла и стулья', 'ep911.html': 'Кресло EP-911', 'nov01.html': 'Рабочее место дома. Организуй его грамотно', 'richard.html': 'Ричард', 'galant.html': 'Галант', 'orioncf.html': 'Орион (на полозьях)', 'msh.html': 'Шкафы-сейфы (МШ)', 'fiksplus.html': 'Фикс плюс', 'task.html': 'Таск', 'nerey.html': 'Нерей', 'iso.html': 'Исо', 'leath.html': 'Кожа', 'leon.html': 'Леон', 'city.html': 'Серия СИТИ', 'jack.html': 'Джек', 'askona.html': 'Аскона', 'shmu.html': 'Шкафы для инвентаря', 'os.html': 'Сейфы офисные (ОС)', 'yappi.html': 'Серия ЯППИ', 'euro_tkan.html': 'Ткань', 'fidgi.html': 'Фиджи', 'ch9801.html': 'Кресло СП-9801', 'karta.html': 'Как нас найти', 'setka.html': 'Сетка', 'taskgtp.html': 'Task', 'ch430.html': 'Chairman 430', 'mobile.html': 'Серия Mobile', 'prestige.html': 'Prestige', 'betta.html': 'BETTA', 'fiks.html': 'Фикс', 'sambagtp.html': 'Самба GTP', 'ken.html': 'Ken', 'minister.html': 'Министр', 'kovrik.html': 'Защитные коврики', 'orion.html': 'Орион', 'teodor.html': 'Теодор', 'relax.html': 'Релакс', 'silwia_podl.html': 'Сильвия с подлокотниками', 'isit.html': 'Исит', 'workplace.html': 'Рабочие места для дома', 'nov15.html': 'Наличие товара на складе — наше преимущество', 'preschoolers.html': 'Мебель для дошкольников', 'drift.html': 'Дрифт', 'bella.html': 'Белла', 'samurai.html': 'Самурай', 'intellekta.html': 'Серия ИНТЕЛЛЕКТА', 'star.html': 'Стар', 'nov07.html': 'Серия МШЛ', 'nov04.html': 'Как выбрать нужный газлифт', 'torus.html': 'Торус', 'neleath.html': 'Искусственная кожа', 'fotogalery.html': 'Фотогалерея', 'seven.html': 'Севен', 'ep705.html': 'EP-705', 'bond.html': 'Бонд', 'admiral.html': 'Адмирал', 'polo.html': 'Поло', 'nov06.html': 'Пластиковые ролики', 'euro_leath.html': 'Кожа', 'dipl.html': 'Дипломат', 'wood.html': 'Материалы: ткань', 'dostavka.html': 'Доставка и сборка', 'kent.html': 'Кент', 'regal.html': 'Регал ринг-бейз', 'kontakts.html': 'Контакты', 'managerch.html': 'Менеджер (хром)', 'divan.html': 'Диваны офисные, пуфы, скамьи', 'stool.html': 'Стул ринг-бейз', 'direktor.html': 'Серия ДИРЕКТОР', 'alexandr.html': 'Александр', 'stolpr.html': 'Столы производственные', 'ep600.html': 'Кресло EP-600', 'nov08.html': 'Ремонт кресел', 'baden.html': 'Серия БАДЕН', 'kredo.html': 'Серия Кредо', 'samba.html': 'Самба'}

for filename, heading in headings.items():
    page = root / filename
    if not page.exists():
        continue
    content = page.read_text(encoding='utf-8')
    label = html_module.escape(heading)
    content = re.sub(r'<h1>.*?</h1>', lambda _: '<h1>' + label + '</h1>', content, count=1, flags=re.S)
    content = re.sub(r'(<div class="breadcrumbs"><a href="index.html">Главная</a> / ).*?(</div>)', lambda m: m[1] + label + m[2], content, count=1, flags=re.S)
    page.write_text(content, encoding='utf-8')
