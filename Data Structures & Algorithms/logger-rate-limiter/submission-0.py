class Logger:

    def __init__(self):
        self.msg_dict = {}
        

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.msg_dict or timestamp >=self.msg_dict[message]:
            self.msg_dict[message] = timestamp + 10
            return True
        return False
        


# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)
