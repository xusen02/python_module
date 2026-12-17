class InvalidStrategyError(Exception):
    def __init__(self, message="What u want?"):
        super().__init__(message)
