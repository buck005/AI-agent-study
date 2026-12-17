
from langchain.tools import tool

@tool
def add_number(a: int, b: int) -> int:
    """两个整数相加"""
    return a + b

result = add_number.invoke({"a": 1, "b": 12})
print(result)

print()

print(f"{add_number.name=}\n{add_number.description=}\n{add_number.args=}")
# add_number.name='add_number'
# add_number.description='两个整数相加'
# add_number.args={'a': {'title': 'A', 'type': 'integer'}, 'b': {'title': 'B', 'type': 'integer'}}


def log_decorator(fn):
    # wrapper 闭包，持有原函数fn
    def wrapper(*args, **kwargs):
        print("===执行前：日志打印===")
        res = fn(*args, **kwargs)  # 执行原始函数
        print("===执行后：日志打印===")
        return res
    return wrapper

def add(a,b):
    return a + b

print("=" * 80)

# 手动包装
add = log_decorator(add)
print(add(1,2))

def log_decorator(fn):
    def wrapper(*args, **kwargs):
        print("执行前")
        r = fn(*args,**kwargs)
        print("执行后", r)
        return r
    return wrapper

@log_decorator
def add(a,b):
    return a+b

print("=" * 80)

add(1,3)

def log(level):
    def decorator(fn):
        def wrapper(*args,**kwargs):
            print(f"[{level}] 调用函数")
            return fn(*args,**kwargs)
        return wrapper
    return decorator

@log(level="warn")
def calc():
    print("calc run")
calc()

print("=" * 80)

class LogDecorator:
    def __init__(self,fn):
        self.fn = fn
    def __call__(self,*args,**kwargs):
        print("类装饰器前置")
        return self.fn(*args,**kwargs)

@LogDecorator
def hello():
    print("hello")
hello()
