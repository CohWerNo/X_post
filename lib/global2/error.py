"""
Это модуль для стандартных сообщений об ошибке.  
Его главная особенность это возможность создовать сообщение так как это нужно, добовляя свой функций и переменные.  

Данный модуль помогает делать однообразные сообщения об ошибке.  

Данный модуль разчитан на то чтобы унаследовать все предоставляемые классы, и сделать уникальные ошибки в которых просто будет иное сообщение.  

Самое главное что нужно помнить это то что при вызове класса как ошибку, вызов новых ошибок в этих классах больше не возможен. Это значит что все функций что могли юы вызывать ошибку, будут возвращять в основном "`bool`".  
"""

from typing import Any
from collections.abc import Callable

class DefaultMessageError:
    """
    Класс для стандартных сообщений об ошибке.  

    Главной особенностью этого класса является возможность писать большие, подробные и читаемые сообщение об ошибке.  
    Достигается это встроенным пополнением специальных ключей и поддержки приоретета вывода сообщений.  

    Данный класс являеться очень модульным и изменяемым, поэтому здесь будут только глобальные переменные для удобства и однообразия сообщений об ошибке для этого проекта.  
    """

    def __init__(self, listObjects:list[str | Any]):
        """
        Создаёт и настрайвает класс для стандартных ошибок.  

        Для большей информаций о том как собрать сообщение для этого класса правильно, можно найти в "`self.listObjects`".

        `<list[str | Any]> listObjects` -- Список в котором находиться сообщение об ошибке.  
        `\\ arg1: str` - Будет являтся ключом.  
        `\\ arg2: Any` - Любой объект.  
        """

        self.transformationKeys:dict[str, Callable[[Any], str]] = {}
        """Ключи для трансформаций.  

        Здесь будут записанны все записанные ключи для трансформаций текста в читаемое сообщение об ошибке.  

        Информацию о том как правильно записать трансформаторный ключь и за другой информацией, можно узнать у самих ключей которые всегда должны начинатся с "`self.tk_`".  
        """

        self.listObjects:list[str | Any] = listObjects
        """Список из ключей и объектов.  

        Данный список по своей сути является словарям, но в отличий от обычного славоря в этот список можно многократно записывать одни и теже ключи, брать элементы по индексу и сам по себе список всегда и на всех версиях `Python` будет упорядочен, то есть все записанные элементы будут в том порядке в котором они были записанны.  

        В своей основе список будет выглядеть следующем образом:  
            ```python
            listObjects = [
                "message", "text",
                "message", ["the", "big", "text"],

                "title", "help", "message", "help message",
            ]
            ```
        Данный пример показывает стандартное сообщение об ошибке, а именно его удобную и читаемую версию для человека.  
        Список не всегда должен так выглядеть, всё зависит от того как конкретно реализованна функция при указанном ключе.  

        Для большей информаций о ключах и тех что доступны, можно узнать у переменных  которые начинаются с "`self.tk_`".  
        """

        self.index_start:int = 0
        """Число с которого начинается массив "`self.listObjects`".  

        ДАННОЕ ЧИСЛО СТОЙТ МЕНЯТЬ ТОЛЬКО ЕСЛИ ПОНИМАЕТЕ ЧТО ДЕЛАЙТЕ!  
        """
        self.index_end:int = 0
        """Число на котором заканчиваються все элементы в массиве "`self.listObjects`".  
        ДАННОЕ ЧИСЛО СТОЙТ МЕНЯТЬ ТОЛЬКО ЕСЛИ ПОНИМАЕТЕ ЧТО ДЕЛАЙТЕ!  

        По умолчанию эта переменная равна "`0`", но при активаций функций "`__str__`" переменная будет означать количество всех объектов что есть в массиве "`self.listObjects`".  
        Если это число поменять то есть риск получить ошибку "`IndexError`", из-за того что проверка на наличее элементов в массиве опирается на эту переменную.  
        """
        self.index:int = self.index_start
        """Индекс объекта для массива "`self.listObjects`".  

        По умолчанию эта переменная равна "`self.index_start`", но при активаций функций "`__str__()`" через эту переменную будут доставатся объекты из указанного списка.  
        При каждой активацией функций "`__str__()`" переменная будет сбрасываться до числа по умолчанию.  
        """

        self.variableMessage:dict[str, Any] = {}
        """Словярь с переменными для "`self.transformationKeys`".  

        Эта переменная нужна для сохранения переменных для использования их в функциях что записанны в "`self.transformationKeys`".  
        Его главная особенность это создание и удаление переменных, их ненужно жоско прописывать в классе как отдельные переменные, можно просто добавить эту переменную в этот словарь.  
        """

        def variableMessage_setVariable_func(m:str) -> str:
            """
            Создаёт стандартное сообщение об ошибке из переданных объектов.  

            `<str> m` -- Ключь.  

            `return <str>` -- Возвращяет итоговое сообщение.  
            """

            key:str = m
            var:Any = self.getNextItem()

            self.variableMessage[key] = var

            return ""
        self.tk_setvar = self.setTransformationKey("setvar", variableMessage_setVariable_func)
        """По умолчанию это переменная равна строке "`setvar`".  

        Данный трансформирующий ключь нужен для создания, перезаписи и удаление локальных переменных.  
        Главная особенность это запись переменных в специальный словарь в котором ими можно свободно упрпвлять от куда удобно, а сами переменные не нужно жоско фиксировать в классе.  

        Стандартные особенности:  
        * Если такой переменной не существовало, то она будет созданна с указанным значением.  
        * Если переменная уже существовала, то она будет перезаписанна новым переданным значением.  

        Переменные идут друг за другом после этого ключа.  
        `arg1 - <str> variable` -- Имя переменной под которым запомниться указанное значение.  
        `arg2 - <object> object` -- Значение что нужно запомнить.  

        Примеры того как можно использовать эту трансформацию.  
        1. Стандартная запись новой переменной:  
            `["setvar", "newvar", 123]`  
        2. Стандартная перезапись существующей переменной:  
            `["setvar", "message_style", False]`  

        """

        def message_func(m:str | list[str|Any]) -> str:
            """
            Создаёт стандартное сообщение об ошибке из переданных объектов.  

            `<str | list[str | Any]> m` -- Сообщение.  

            `return <str>` -- Возвращяет итоговое сообщение.  
            """

            style:bool = self.variableMessage["message_style"]

            # Если объект являеться массивом.
            if isinstance(m, list):
                # Все внутренние объекты преобразуем в строку.
                for i in range(0, len(m), 1):
                    if not isinstance(m, str):
                        m[i] = str(m[i])

                if style:
                    return "\n".join(m) + "\n"
                else:
                    return "".join(m)

            # Если объект не являеться строкой, то преобразовываем в строку.
            elif not isinstance(m, str):
                m = str(m)

            if style:
                return m + "\n"
            else:
                return m
        self.tk_message = self.setTransformationKey("message", message_func)
        """По умолчанию переменная равна строке `"message"`.  
        
        Создаёт стандартное и читаемое сообщение об ошибке.  

        Существующие переменные для изменения логики сборки:  
        * `<bool> message_style = True` -- Нужноли использовать стандартную стилизацию всего переданного сообщения?  

        Запись сообщения поддерживает несколько видов:  
        1. Это простая страка кторая просто выведется.  
        2. Это запись сообщения в виде массива где текст разбивается на несколько разных через новую строку.  

        Примеры того как можно записать переменную.  
        1. Запись единственной строки:  
            `["message", "This is a message"]`  
        2. Запись несколько строк в одном массиве:  
            `["message", ["This.", "Is.", "A.", "Big.", "Message."]]`  
        """
        self.setVariableMessage("message_style", True)

        def newLine_func(m:Any) -> str:
            """
            Создаёт стандартное сообщение об ошибке из переданных объектов.  

            `<str | list[str | Any]> m` -- Сообщение.  

            `return <str>` -- Возвращяет итоговое сообщение.  
            """

            self.index -= 1
            return "\n"

        self.tk_nl = self.setTransformationKey("nl", newLine_func)
        """По умолчанию переменная равна строке `"nl"`.  
        
        Вставляет символ переноса строки или символ новой строки (`\\n`).

        Переменная не требует специальных аргументов или чего либо ещё.  
        """

    def setVariableMessage(self, key:str, value:object) -> str:
        """
        Устанавдивает ключь для локальных переменных для кориктеровки создания сообщений об ошибке.
        
        Стандартные особенности:  
        * Если ключа не существует, то он будет создан вместе с указанным значением.  
        * Если ключ существует, то он будет перезаписан новым значением.  

        `<str> key` -- Ключь под которым запишется значение.  
        `<object> value` -- Значение что будет установленно по умолчанию.  

        `return <str>` -- Возвращяет ключь что был передан в эту функцию.  
        """

        self.variableMessage[key] = value

        return key

    def delVariableMessage(self, key:str) -> bool:
        """
        Удаляет ключь вместе со значением.  

        `<str> key` -- Ключь который нужно удалить.  

        `return <bool>`  
        `* True` - Если ключь был успешно удалён, то возвращяется "`True`".  
        `* False` - Если при удалений ключа возникла ошибка, то возвращяется "`False`".  
        """

        if self.hasVariableMessage(key):
            del self.variableMessage[key]
            return True
        return False

    def hasVariableMessage(self, key:str) -> bool:
        """
        Проверяет ключь на существование в словаре.  

        `<str> key` -- Ключь который надо проверить на существование в словаре.  

        `return <bool>`
        `True` - Если ключь существует, то возвращяется `True`.  
        `False` - Если ключа не существует, то возвращяется `False`.  
        """

        if key in self.variableMessage:
            return True
        return False

    def setTransformationKey(self, key:str, function:Callable[[Any], str]) -> str:
        """
        Устанавливает ключь для функций что будет трансформировать указанные данные в конечное сообщение.  
        
        Стандартные особенности:  
        * Если ключа не существует, то он будет создан вместе с указанным значением.  
        * Если ключ существует, то он будет перезаписан новым значением.  

        `<str> key` -- Ключь под которым запишется функция.  
        `<Callable(Any) -> str> function` -- Функция которая будет активирована при нахождений записанного ключа.  

        `return <str>` -- Возвращяет ключь что был передан в эту функцию.  
        """

        self.transformationKeys[key] = function

        return key

    def delTransformationKey(self, key:str) -> bool:
        """
        Удаляет ключь для трансформаций данных, если он существует.  

        `<str> key` -- Ключь который нужно удалить.  

        `return <bool>`  
        `* True` - Если ключь был успешно удалён, то возвращяется "`True`".  
        `* False` - Если при удалений ключа возникла ошибка, то возвращяется "`False`".  
        """

        if self.hasTransformationKey(key):
            del self.transformationKeys[key]
            return True
        return False
    
    def hasTransformationKey(self, key:str) -> bool:
        """
        Проверяет ключь на существование в словаре.  

        `<str> key` -- Ключь который надо проверить на существование в словаре.  

        `return <bool>`
        `True` - Если ключь существует, то возвращяется `True`.  
        `False` - Если ключа не существует, то возвращяется `False`.  
        """

        if self.transformationKeys.get(key):
            return True
        return False

    def getItem(self, index:int) -> Any:
        """
        Возвращяет элемент по указанному индексу из списка "`self.listObjects`".  
        
        `<int> index` -- Индекс по которому будет получен элемент.  

        `return <Any>` -- Возвращяет элемент по указанному индексу из списка "`self.listObjects`".  
        `* None` - При неудаче возвращяется "`None`".  
        """

        if self.index_start < index and index < self.index_end:
            return self.listObjects[index]

        return None

    def getNextItem(self, addNumberToIndex:int=1) -> Any:
        """
        Возвращяет следующий элемент из списка "`self.listObjects`".  
        Функция позволяет заранее добавить нужное число в "`self.index`".  

        `<int> addNumberToIndex = 1` -- Число что будет добавленно к переменной "`self.index`".  
    
        `return <Any>` -- Возвращяет элемент что находился по индексу "`self.index + 1`" в массиве "`self.listObjects`".  
        """

        saveIndex = self.index + 1
        self.index += addNumberToIndex
        return self.getItem(saveIndex)

    def __str__(self) -> str:
        """
        Собирает все переданные переменные и строки в единое сообщение об ошибке.  

        `return <str>` -- Итоговое сообщение об ошибке.  
        """

        finallyText = []
        listObjects = self.listObjects

        # Основной цикл для создания итогового текста.
        self.index = self.index_start
        self.index_end = len(listObjects)

        while self.index < self.index_end:
            key:str = listObjects[self.index]
            self.index += 1
            value:Any = listObjects[self.index]

            # Если ключь существует, то находим функцию под ключом и активируем её.
            if self.hasTransformationKey(key):
                functionTransoframtion = self.transformationKeys[key]
                finallyText.append(functionTransoframtion(value))
            else:
                # Создание и вывод ошибки.
                createError = MainMessageError([])
                createError.listObjects = [
                    createError.tk_object, "Имя", key, createError.tk_message, "Не было найдено в словаре.",
                    createError.tk_nl,
                    createError.tk_title, "Помощь", createError.tk_message, "Чтобы исправить ошибку просто переменуйте переменную на существующюю, или используете специальную переменную (`self.tk_{имя_функций}` - `self.tk_nl`).",
                    createError.tk_nl,
                    createError.tk_arguments, "Список существующих переменных", list(self.transformationKeys.keys())
                ]
                raise NameError(str(createError))

            self.index += 1

        return "".join(finallyText)



class MainMessageError (DefaultMessageError):
    """
    Основной класс для вывода информативных ошибок.  
    Данный класс нужен для однообразия сообщений при ошибках.  

    Данный класс был специально создан для того чтобы его унаследовать и добавить пару вещей по нужде.  
    """

    def __init__(self, listObjects:list[str | object]):

        super().__init__(listObjects)

        def arguments_func(m:str) -> str:
            """
            Создаёт стандартное сообщение об ошибке из переданных объектов.  

            `<str> m` -- Переменные.  

            `return <str>` -- Возвращяет итоговое сообщение.  
            """

            # Выставление удобных переменных.
            message:str = m
            arguments:list[str | Any] = self.getNextItem()

            # Проверка на жоское совподение с классом, для избежания ошибок.
            if not isinstance(message, str):
                return ""
            if not isinstance(arguments, list):
                return ""

            # Создание визуально удобного массива.
            finallyMessage = [message, ": [ "]
            f = False
            for i in arguments:
                # Устанавливает ", " после первого элемента в самом начале.
                # Без этого сообщение выглядело как не разрывный текст с разными кусочками.
                if f:
                    finallyMessage.append(", ")
                else:
                    f = True
                finallyMessage.append("\"")
                finallyMessage.append(str(i))
                finallyMessage.append("\"")
            finallyMessage.append(" ]")

            return "".join(finallyMessage)
        self.tk_arguments = self.setTransformationKey("arguments", arguments_func)
        """По умолчанию переменная равна строке `"arguments"`.  

        Создаёт сообщение из визуального списка, в котором будут переданные элементы в виде визуальной строки.  
        Сами элементы будут преобразованны в строку.  

        `arg1 - <str> message` -- Сообщение что будет перед списком. В конце обязательно ставится "`:`".  
        `arg2 - <list[str, Any]> listArguments` -- Список с элементами которые будут выведены.  

        Примеры того как можно записать переменную.  
        1. Стандартная запись для написания существующих переменных где либо:  
            `["arguments", "All existing variables", ["myVar", "myVar2", "myVar3"]]`  
        """

        def object_func(m:str) -> str:
            """
            Создаёт стандартное сообщение об ошибке из переданных объектов.  

            `<str> m` -- Переменные.  

            `return <str>` -- Возвращяет итоговое сообщение.  
            """

            addNextMessage:bool = self.variableMessage["objectError_addNextMessage"]

            # Выставление удобных переменных.
            message:str = m
            objectS:str = self.getNextItem()

            # Проверка на жоское совподение с классом, для избежания ошибок.
            if not isinstance(message, str):
                return ""
            if not isinstance(objectS, str):
                return ""

            # Создание визуально удобного массива.
            finallyMessage = [message, ": \"", objectS, "\""]

            ## Добавляем " -- " если следующий текст это "message".
            nextItemIsMessage = self.getNextItem(0)
            if nextItemIsMessage == self.tk_message and addNextMessage:
                finallyMessage.append(" -- ")
            else:
                finallyMessage.append("\n")

            return "".join(finallyMessage)
        self.tk_object = self.setTransformationKey("object", object_func)
        """По умолчанию переменная равна строке `"object"`.  
        Создаёт сообщение с явным указанным объектом в котором и произошла ошибка, или из-за которого эта ошибка и произошла.

        Существующие переменные для изменения логики сборки:  
        * `<bool> objectError_addNextMessage = True` -- Нужноли добавлять следующее сообщение, что будет начинатся с ключа "`"message"`"?  

        `arg1 - <str> startMessage` -- Небольшое начальное сообщение, по типу "`В переменеой: "object"`".  
        `arg2 - <str> object` -- Объект в котором или из-за которого и произошла это ошибка. Сам объект будет явно указан в "`"object"`".

        Опциональные дополнения.
        `arg3 - <str> message` -- Если после второго аргумента сразу будет идти трансформаторный ключь `"message"`, то после всего сообщение появится "` -- `" после которого будет идти сообщение что было в трансформаторном ключе `"message"`.  

        Примеры того как можно записать переменную.  
        1. Стандартное запись сообщения:  
            `["objectError", "In variable", object]`  
        2. Запись большого сообщения, для более подробной ошибки:
            `["objectError", "In variable", object, "message", ["Yes", "This is bad."]]`
        """
        self.setVariableMessage("objectError_addNextMessage", True)

        def title_func(m:str) -> str:
            """
            Создаёт стандартное сообщение об ошибке из переданных объектов.  

            `<str> m` -- Переменные.  

            `return <str>` -- Возвращяет итоговое сообщение.  
            """

            # Выставление удобных переменных.
            title:str = m
            message:str = self.getNextItem(0)

            # Проверка на жоское совподение с классом, для избежания ошибок.
            if not isinstance(title, str):
                return ""
            if not isinstance(message, str):
                return ""

            # Создание итогового сообщения.
            if message == self.tk_message:
                return "".join([title, ":\n"])
            return "" 

        self.tk_title = self.setTransformationKey("title", title_func)
        """По умолчанию переменная равна строке `"title"`.  
        Удобное обозначение загаловка или определение целого блока со сообщением.  

        `arg1 - <str> titleText` -- Текст загаловка, после которого ставится "`:`".  
        `arg2 - <<str> message> message` -- Если следующий ключь будет трансформаторным ключом "`"message"`", то появится загаловок вместе с сообщением.  

        Примеры того как можно записать переменную.  
        1. Стандартное запись сообщения:  
            `["title", "Help", "message", "Block with message"]`  
        """

__version__ = "1.0.0"
__all__ = [
    "DefaultMessageError",
    "MainMessageError",
]

if __name__ == "__main__":
    createError = MainMessageError([
        "message", ["Hi", "h2"],
        "message", bool,
        "setvar", "message_style", False,
        "message", [str, DefaultMessageError, "\n"],
        "setvar", "message_style", True,
        "object", "root-1", "folder-1",
        "setvar", "objectError_addNextMessage", False,
        "object", "non rrr", "non fff",
        "message", ["hmmmmmm", "aaaaaa"],
        "setvar", "objectError_addNextMessage", True,
        "object", "root", "folder",
        "message", "hi3",
        
        "object", "Root2", "folder2",
        "message", "hi4",
 
        "arguments", "www", ["zzz", "zzzzzzz", "sleep", "zz  |o-¬"],
    ])
    raise KeyError(str(createError))
    #print(str(createError))
