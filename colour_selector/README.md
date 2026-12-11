# colour_selector

Скрипт отслеживает цвет `#D54445` в области `REGION` и при его появлении
кликает по пикселю этого цвета, ближайшему к центру найденной области.

```bash
cd /Users/goreluk/dev/personal-projects/colour_selector
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python colour_selector.py
```

Настройте `REGION`, `TARGET`, `TOL` и `MIN_PIXELS` в `colour_selector.py`
под нужное окно и цвет. Для остановки переместите указатель мыши в верхний
левый угол экрана или нажмите `Ctrl+C`.

В macOS выдайте терминалу разрешения **Screen Recording** и
**Accessibility** в System Settings -> Privacy & Security, иначе захват
экрана или клик не сработают.
