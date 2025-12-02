import langchain
from rich.traceback import install
install()
def main():
    print("Hello from modern-python!")
    return 1/0


if __name__ == "__main__":
    main()
    print(f"LangChain version: {langchain.__version__}")
    print("hello")
