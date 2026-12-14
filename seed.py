import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from enable.models import Member, Concert, Comment
from django.contrib.auth.models import User
from django.utils import timezone
from django.utils.text import slugify
from django.core.files.base import ContentFile
from datetime import timedelta
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import random


def generate_data():
    author = User.objects.first()
    if not author:
        author = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Создан пользователь 'admin'")

    Member.objects.all().delete()
    Concert.objects.all().delete()
    print("Старые данные очищены.")

    members = [
        ("Bratishkinoff", "Король СНГ-стриминга", "Владимир Семенюк, известный как Bratishkinoff. Лидер объединения 89SQUAD. Его стримы — это масштабные шоу с участием других звезд.", ["СНГ", "Хайп", "CS2"], "https://www.twitch.tv/bratishkinoff", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/bratishkin.jpg.jpg"),
        ("Buster", "Легенда стриминга", "Вячеслав Леонтьев. Один из пионеров стриминга в СНГ, установил рекорд по просмотрам.", ["СНГ", "Олдскул"], "https://www.twitch.tv/buster", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/buster.jpg.jpg"),
        ("StRoGo", "Топ-10 Twitch", "Иван Шурпатов. Единственный русскоязычный стример, попавший в мировой топ-10 Twitch.", ["СНГ", "CS2"], "https://www.twitch.tv/strogo", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/Strogo.jpg.jpg"),
        ("Stariy_Bog", "Ночной эфир", "Старый Бог (Станислав). Один из ветеранов русскоязычного Twitch. Спокойный и рассудительный стиль общения.", ["СНГ", "Dota 2"], "https://www.twitch.tv/stariy_bog", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/stariy.jpg.webp"),
        ("m3wsu", "4к ELO в CS2", "Стример с уникальным стилем. Часто играет в CS2 и другие популярные игры.", ["СНГ", "CS2"], "https://www.twitch.tv/m3wsu", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/m3wsu.jpg.jpg"),
        ("mokrivskyi", "Забрал сердца миллионов", "Известный стример и контент-мейкер. Славится нестандартными подходами к контенту.", ["СНГ", "CS2"], "https://www.twitch.tv/mokrivskyi", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/mokrivskyi.jpg"),
        ("zxcursed", "Самый скандальный", "Один из самых ярких и эпатажных стримеров СНГ. Побил мировой рекорд по просмотрам на Twitch.", ["СНГ", "Dota 2"], "https://www.twitch.tv/zxcursed", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/zxcursed.jpg.jpg"),
        ("Deko", "Главное лицо CS2", "Денис Жуков, известный как Deko. Один из самых популярных русскоязычных стримеров.", ["СНГ", "CS2"], "https://www.twitch.tv/deko", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/deko.jpg.jpg"),
        ("des0ut", "Утренний стример", "Молодой и амбициозный стример, который быстро набрал популярность. Стримит CS2.", ["СНГ", "CS2"], "https://www.twitch.tv/des0ut", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/des0ut.jpg.jpg"),
        ("Nix", "Голос Dota 2", "Александр Левин, известный как Nix. Голос Dota 2 и популярный стример.", ["СНГ", "Dota 2"], "https://www.twitch.tv/nix", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/Nix.jpg.jpg"),
        ("ALOHADANCE", "Король непредсказуемости", "Известный стример и бывший профессиональный игрок в Dota 2.", ["СНГ", "Dota 2"], "https://www.twitch.tv/alohadance", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/ALOHADANCE.jpg.jpg"),
        ("Iceberg", "Не боится говорить", "Стример с уникальным стилем и прямолинейными высказываниями.", ["СНГ", "Dota 2"], "https://www.twitch.tv/iceberg", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/iceberg.jpg.jpg"),
        ("RAMZES666", "Титулованный про-игрок", "Роман Кушнарев, известный как RAMZES666. Титулованный про-игрок в Dota 2.", ["СНГ", "Dota 2"], "https://www.twitch.tv/ramzes666", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/ramzes.jpg.jpg"),
        ("SilverName", "Легенда Hearthstone", "Станислав Дмитриев, известный как SilverName. Легенда Hearthstone в СНГ.", ["СНГ", "Hearthstone"], "https://www.twitch.tv/silvername", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/silvername.jpg.jpg"),
        ("PashaBiceps", "Поляк с сердцем СНГ", "Ярослав Яжомбковски, известный как PashaBiceps. Легенда CS:GO.", ["СНГ", "CS2"], "https://www.twitch.tv/pashabiceps", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/pashabiceps.jpg.jpg"),
        ("s1mple", "Величайший игрок", "Александр Костылев, известный как s1mple. Величайший игрок в истории CS:GO.", ["СНГ", "CS2"], "https://www.twitch.tv/s1mple", "https://raw.githubusercontent.com/Inv1Ven/twitch-blog/main/static_avatars/S1mple.jpg.jpg"),
    ]

    print("Генерируем музыкантов...")
    count = 0
    for name, role, bio, tags_list, twitch_url, avatar_url in members:
        slug = f"{slugify(name)}-{count}"
        member = Member.objects.create(
            name=name,
            role=role,
            bio=bio,
            slug=slug,
            status=Member.Status.PUBLISHED,
            publish=timezone.now() - timedelta(days=count),
            social_url=twitch_url,
            photo=avatar_url,  
        )
        member.tags.set(tags_list)
        ...

        try:
            img = Image.new('RGB', (200, 200), color=(random.randint(50, 120), random.randint(50, 120), random.randint(50, 120)))
            draw = ImageDraw.Draw(img)
            first_letter = name[0].upper()
            try:
                font = ImageFont.truetype("arial.ttf", 100)
            except:
                font = ImageFont.load_default()
            draw.text((70, 50), first_letter, fill="white", font=font)
            output = BytesIO()
            img.save(output, format='PNG')
            member.photo.save(f"{slug}.png", ContentFile(output.getvalue()), save=True)
        except Exception as e:
            print(f"Ошибка генерации фото для {name}: {e}")

        print(f"[{count+1}/{len(members)}] {name} добавлен.")
        count += 1

    concerts = [
        ("Весенний концерт", "Московская филармония", "Москва", 5),
        ("Джазовая ночь", "Клуб «Космонавт»", "Санкт-Петербург", 12),
        ("Классика на бис", "Большой зал консерватории", "Москва", 20),
        ("Открытие сезона", "Дом музыки", "Казань", 30),
    ]

    for title, venue, city, days in concerts:
        Concert.objects.create(
            title=title,
            date=timezone.now() + timedelta(days=days),
            venue=venue,
            city=city,
            ticket_url="https://example.com/tickets",
            description="Не пропустите!"
        )
    print(f"Добавлено {len(concerts)} концертов.")

    member = Member.objects.first()
    if member:
        Comment.objects.create(
            member=member,
            name="Зритель",
            email="test@example.com",
            body="Потрясающее выступление! Обязательно приду ещё."
        )
        print("Добавлен тестовый отзыв.")

    print("Готово!")


if __name__ == '__main__':
    generate_data()