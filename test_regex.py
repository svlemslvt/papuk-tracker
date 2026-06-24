import re
import json

# кусок как в HTML
js_obj = 'itemsMapping:{"1":{item_id:1,name:"item_blink",displayName:"Blink Dagger",price:2250,category:"major"}}'

# 1) вырезаем ВСЁ после itemsMapping:
value = js_obj.split("itemsMapping:")[1]

# 2) оборачиваем ключом, чтобы стал валидным JSON
wrapped = '{"itemsMapping": ' + value + '}'

# 3) регулярка: ищем слово перед :, но не если перед ним уже есть кавычка
json_str = re.sub(r'(?<!")(\w+)(?=:)', r'"\1"', wrapped)

print("После всех преобразований:")
print(json_str)
print()

try:
    data = json.loads(json_str)
    print("JSON успешно распаршен!")
    for item_id, item in data["itemsMapping"].items():
        print(f"  {item_id}: {item['displayName']} (${item['price']})")
except json.JSONDecodeError as e:
    print(f"Ошибка: {e}")

