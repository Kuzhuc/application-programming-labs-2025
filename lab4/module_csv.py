import pandas as pd
import soundfile as sf
import matplotlib.pyplot as plt


def read_annotation(annotation_name: str) -> pd.DataFrame:
    '''
    Принимает на вход имя файла-аннотации.
    Считывает его и возвращает объект класса DataFrame.
    '''
    try:
        return pd.read_csv(annotation_name)
    except FileNotFoundError:
        raise FileNotFoundError("File not found: ", annotation_name)


def get_absolutes(annotation_name: str) -> pd.Series[str]:
    '''
    Принимает на вход имя файла-аннотации.
    Возвращает список абсолютных путей к аудиофайлам.
    '''
    df = read_annotation(annotation_name)
    return df["absolute_path"]


def get_lengths(annotation_name: str) -> list[int]:
    '''
    Принимает на вход имя файла-аннотации.
    Возвращает список длин аудиофайлов.
    '''
    absolutes = get_absolutes(annotation_name)
    lengths = []
    for filename in absolutes:
        data, samplerate = sf.read(filename)
        lengths.append(len(data) // samplerate)
    return lengths


def add_column(annotation_name: str) -> None:
    '''
    Принимает на вход имя файла-аннотации.
    Добавляет в указанный файл столбец длин аудиофайлов и заполняет его.
    '''
    df = pd.read_csv(annotation_name)
    lengths = get_lengths(annotation_name)
    df["length"] = lengths
    df.to_csv(annotation_name, index=False)


def sort_by_length(annotation_name: str, output: str = "") -> None:
    '''
    Принимает на вход имя файла-аннотации и имя файла вывода (если не указано, перезаписывает исходный).
    Сортирует аудиофайлы по длине.
    '''
    df = read_annotation(annotation_name)
    if output == "":
        output = annotation_name
    df_sorted = df.sort_values("length", ascending=True)
    df_sorted.to_csv(output, index=False)


def filter_by_length(annotation_name: str, min_length: int, max_length: int, output: str = "") -> None:
    '''
    Принимает на вход имя файла-аннотации, минимальное и максимальное значение длины и имя файла вывода (если не указано, перезаписывает исходный).
    Фильтрует аудиофайлы по указанному диапазону длины.
    '''
    df = read_annotation(annotation_name)
    if output == "":
        output = annotation_name
    filtered_df = df[(df["length"] >= min_length) & (df["length"] <= max_length)]
    if len(filtered_df):
        filtered_df.to_csv(output, index=False)


def visualize(annotation_name: str) -> None:
    '''
    Принимает на вход имя файла-аннотации.
    Выводит на экран гистограмму с сортированными аудиофайлами и их длинами.
    '''
    df = read_annotation(annotation_name)
    df.plot(kind="bar")
    plt.show()