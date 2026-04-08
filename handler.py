import json
import pandas as pd

renames_construction_format = {'Билборд': 'Билборды', 'Арка': 'Арки', 'Путепровод': 'Мосты',
                               'Брандмауэр': 'Брандмауэры', 'Ситиборд': 'Ситиборды', 'Световой короб': 'Сити-форматы',
                               'Юнипол': 'Обоснованный маппинг', 'Мегаборд': 'Обоснованный маппинг'}

renames_display_type = {'Призматрон': 'Призматрон', 'Призмавижн': 'Призматрон', 'LED - экран': 'Видеоэкран',
                        'Обычная плоскость без признаков смены изображения': 'Статика',
                        'Светодиодный экран': 'Видеоэкран', 'Экран': 'Видеоэкран', 'Скролл': 'Скроллер'}
def read_data():
    with open('data.txt', 'r', encoding='UTF-8') as file:
        text = file.read()
        for el in ['<html>', '<head>', '</head>', '<body>', '</body>', '</html>']:
            text = text.replace(el, '')
        data = json.loads(text)
    return data
# print(data)

def formatter_for_data(data):
    global renames_display_type, renames_construction_format
    content = {}
    for el in data:
        # print(data[el])
        try:
            flag = True
            data[el]['PROPERTY_TYPE_VALUE'] = renames_construction_format[data[el]['PROPERTY_TYPE_VALUE']]
        except:
            flag = False
            data[el]['PROPERTY_TYPE_VALUE'] = renames_display_type[data[el]['PROPERTY_TYPE_VALUE']]
        if flag:
            content[el] = {'uid': data[el]['ID'], 'address': data[el]['NAME'], 'name': data[el]['PROPERTY_SIDE_VALUE'],
                           'lon': round(float(data[el]['PROPERTY_LONGITUDE_VALUE']), 2),
                           'lat': round(float(data[el]['PROPERTY_LATITUDE_VALUE']), 2),
                           'construction_format': data[el]['PROPERTY_TYPE_VALUE'],
                           'display_type': 'Null', 'lighting': 'Not found', 'size': 'Not found',
                           'Material': 'Not found'}
        if not flag:
            content[el] = {'uid': data[el]['ID'], 'address': data[el]['NAME'], 'name': data[el]['PROPERTY_SIDE_VALUE'],
                           'lon': round(float(data[el]['PROPERTY_LONGITUDE_VALUE']), 2),
                           'lat': round(float(data[el]['PROPERTY_LATITUDE_VALUE']), 2),
                           'construction_format': 'Null',
                           'display_type': data[el]['PROPERTY_TYPE_VALUE'], 'lighting': 'Not found', 'size': 'Not found',
                           'Material': 'Not found'}
    # print(content)
    return content

def create_results(content):
    with open('result.json', 'w') as result_file:
        json.dump(content, result_file)

    df = pd.DataFrame.from_dict(content, orient='index')
    df.to_excel('result.xlsx', index=True)


    # content = {}
    # for line in file.readlines():
    #     line = line.rstrip()
    #     line = line.strip()
    #
    #     if line in ['<html>', '<head>', '</head>', '<body>', '</body>', '</html>']:
    #         continue
    #     else:
    #         print(json.JSONDecoder(line))
    #         content
