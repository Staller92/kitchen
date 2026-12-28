# Кухня 3655: от 3D-скана до чертежей для производства

Проект кухни, который ИИ (Claude) сделал по скану комнаты и пожеланиям голосом. На выходе не картинка, а комплект для мастерской: деталировка, присадка, вырезы под технику, DXF и файл для ViyarPro. Код можно взять для другого шкафа или кухни.

*A kitchen designed with AI from a 3D room scan: parametric parts model in Python, shop drawings, DXF per part and a ViyarPro import file. Docs are in Russian, drawings in Russian and Polish.*

![Кухня вечером](results/1_render/kuhnya_vecher.jpg)

## Результаты

| Что | Где |
|---|---|
| Рендеры: вечер, день, витрина крупно | [results/1_render](results/1_render) |
| Сборочный чертёж на одном листе, 1:10 | [по-русски](results/2_production/Kuhnya_3655_sborochnyi.pdf), [po polsku](results/2_production/Kuchnia_3655_zlozeniowy.pdf) |
| Альбом чертежей, 38 листов A3 | [по-русски](results/2_production/Kuhnya_3655_chertezhi.pdf), [po polsku](results/2_production/Kuchnia_3655_rysunki.pdf) |
| DXF 1:1, один файл на деталь (петли Müller или Hettich) | [zip](results/2_production/Kuhnya_3655_DXF.zip) |
| Список деталей с размерами под пилу и кромкой | [CSV](results/2_production/Lista_elementow.csv) |
| Файл для импорта в ViyarPro | [.project](results/2_production/VP_kuchnia_3655.project) |
| Шкафы под вытяжки, подбор и цоколь посудомойки | [results/3_appliances](results/3_appliances) |
| Презентация для клиента, **ранний вариант** | [PDF](results/4_client_deck/Prezentaciya_rannii_variant.pdf) |

![Сборочный чертёж](docs/img/sborochnyi.jpg)

> Презентация сделана раньше чертежей: посудомойка в ней 45 см, а не 60, поэтому часть шкафов другой ширины. Цена 11 632,28 zł относится к тому варианту. Для производства верны только файлы из `results/2_production`.

## Как это устроено

```mermaid
flowchart TB
  A[3D-скан комнаты] --> B[Размеры ниши]
  V[Пожелания голосом] --> C
  B --> C[Модель: каждая деталь в Python]
  T[Схемы техники] --> C
  C --> D{Проверка}
  D -- ошибка --> C
  D -- чисто --> E[Чертежи, DXF, список, .project]
  C --> R[Рендер]
  E --> F[ViyarPro: проверка под станок, раскрой, цена]
  F -- станок не сделает --> C
```

Главное решение: все файлы получаются из одной модели `src/model.py`. Поменяли размер, запустили сборку, и детали, отверстия, DXF и список выпускаются заново вместе. Соседние шкафы при этом сдвигают в модели самому, а пересечения найдёт проверка.

Подробнее:
- [Процесс по шагам](docs/process.md): что делал ИИ, что решал человек, где были ошибки
- [ViyarPro](docs/viyarpro.md): что умеет, как импортировать, какие детали станок не примет
- [Как использовать для своего проекта](docs/reuse.md)

## Технологии

| Задача | Чем сделано |
|---|---|
| Модель, проверки | Python без CAD-программы, `src/engine.py`, `src/model.py`, `src/check.py` |
| Чертежи | Python → SVG → PDF через Chrome |
| DXF | [ezdxf](https://ezdxf.mozman.at/) |
| Импорт в ViyarPro | свой экспорт в GibLab XML (`.project`), `src/giblab.py` |
| Скан | NumPy, OpenCV и небольшой растеризатор на C |
| Рендер | Blender Cycles из Python (`bpy`), текстуры генерирует код |
| Проектирование и код | Claude, работа в ViyarPro через Claude in Chrome |

## Запуск

Нужны Python 3.12+, Google Chrome и шрифт [Inter](https://rsms.me/inter/).

```bash
pip install -r requirements.txt
bash src/build.sh                    # вся кухня: проверка и файлы в results/2_production
bash examples/shkaf_600/build.sh     # простой пример: один шкаф
bash appliances/build.sh             # шкафы под вытяжки и посудомойка
python3 scan/measure.py ПАПКА_СКАНА ВИДЫ   # развёртки и размеры по своему скану

pip install bpy && cd render         # рендер, 7–9 минут на кадр на двух ядрах
python3 tex.py && python3 go.py a 1680 1050 72 vecher.png .85
```

## Что в папках

```
src/          движок, модель кухни, проверка, чертежи, DXF, .project
scan/         размеры и развёртки из 3D-скана
render/       сцена и текстуры
appliances/   чертежи шкафов под конкретную технику
examples/     минимальный пример для старта
docs/         процесс, ViyarPro, повторное использование
results/      готовые файлы
```

## Состояние на 28.12.2026

Готово: 114 деталей, 110 видов, 225 соединений проверены программой, ошибок нет. Белые корпуса (60 видов) проверены в ViyarPro: 2 469,90 zł с раскроем и присадкой, без фасадов и фурнитуры, цена на 24.12.2026.

Не сделано:
- **По этим чертежам ещё ничего не изготовлено.** До раскроя их должен проверить мебельщик.
- Нишу, потолок и модели техники нужно подтвердить: список на листе 5 альбома.
- Бежевые фасады, шкаф мойки, задние стенки и мелочь в ViyarPro импортированы, но без плит из каталога и цены.
- Столешница и стеклянные двери в `.project` не входят, они заказываются отдельно.
- Ход фасада посудомойки при открывании проверить на самой машине.

Скан и фотографии квартиры в репозиторий не выложены.
