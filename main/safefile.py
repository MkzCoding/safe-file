class SafeFile:
    def __init__(self,filename,mode="r",log_to="console",error_file="errors.txt"):
        self.filename = filename
        self.mode = mode
        self.file = None
        self.log_to = log_to
        self.error_file = error_file

    def __enter__(self):
     try:
        self.file = open(self.filename,self.mode)
        return self.file
     except Exception as e:
         self._log_error(type(e), e)
         raise
    
    def __exit__(self, exc_type, exc_value, tb):
        if exc_type:
            self._log_error(exc_type, exc_value)
        if self.file:
            self.file.close()
        return False
    
    def _log_error(self,exc_type, exc_value):
        message = f"{exc_type.__name__}: {exc_value}\n"
        if self.log_to == "console":
            print(f"[SafeFile Error] {message.strip()}")
        elif self.log_to == "file":
            with open(self.error_file, "a") as log:
             log.write(message)
        else:
            print(f"[SafeFile Error] {exc_type.__name__}: {exc_value}")


try:
    with SafeFile("data.txt", "r", log_to="file") as f:
        content = f.read()
except Exception as e:
    print("Caught exception outside", e)

try:
    with SafeFile("data.txt", "r", log_to="file",log_to_file="notfound.txt") as f:
        content = f.read()
except Exception as e:
    print("Caught exception outside", e)