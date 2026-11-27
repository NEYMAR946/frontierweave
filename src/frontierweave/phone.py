"""App registration boundary, with no arbitrary scripts or external app access."""
from .economy import validate
class Phone:
    def __init__(self,economy):
        self.economy=economy
    def dispatch(self,app_id,command_id,action,args=None):
        if app_id!="business":
            raise ValueError("app not registered")
        validate(action,args)
        return self.economy.execute(command_id,action,args)
