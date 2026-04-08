from typing import Type
from database import create_db, create_insert_request

def should_i_create_db(bool_create_db=False):
    def dataclass(cls: Type):
        fields = cls.__annotations__
        cls.id = 0
        data_dict_for_insert_db = {}
        def __init__(self, *args):
            cls.id += 1
            self.id = cls.id
            for i, key in enumerate(fields.keys()):
                if isinstance(args[i], fields[key]):
                    data_dict_for_insert_db[f'{key}'] = args[i]
                    setattr(self, key, args[i])
                else:
                    raise ValueError(f' Поле {key} должно быть {fields[key]}, однако, {[args[i]]} - {type(args[i])}')
            if bool_create_db:
                create_db(self.__class__.__name__.lower(), fields)
                create_insert_request(self.__class__.__name__.lower(), data_dict_for_insert_db)

        def __repr__(self):
            # print(self)
            # for key in fields.keys():
            #     print(key, getattr(self, key))
            return f'class {self.__class__.__name__} '+ f'#{self.id} ('+ ', '.join([f"{key}: {getattr(self, key)}" for key in fields.keys()]) + ')'

        def __eq__(self, another):
            # if type(self) == type(another) and getattr([key for key in self.fields.keys(), another):
            #     return True

            return all([getattr(self, key) == getattr(another, key) for key in fields.keys()]) and type(self) == type(another)



        cls.__init__ = __init__
        cls.__repr__ = __repr__
        cls.__eq__ = __eq__

        return cls

    return dataclass




@should_i_create_db(False)
class User:
    username: str
    age : int

@should_i_create_db(True)
class Doctor:
    name: str
    age: int
    competitions: float #0.0 <= x <= 100.0
    education: bool

john_marston = User('Arthur', 36)
boring_xavier = User('Mr. Smile', 698)
artur_morgan = User('Arthur', 36)
dutch_van_der_linde = User('Dutch', 52)

real_doctor = Doctor('Иван Баденхоф', 77, 68.9, True)
not_real_doctor = Doctor('Наден Гиобманов', 43, 17.5, False)
bad_doctor = Doctor('Кувалд Незнаев', 64, 34.1, True)
best_doctor = Doctor('Леший', 7568, 99.8, False)









