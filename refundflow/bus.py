class EventBus:
    def __init__(self):
        self._subs = {}
        self.published = []

    def subscribe(self, name, handler):
        self._subs.setdefault(name, []).append(handler)

    def publish(self, event):
        self.published.append(event)
        for handler in self._subs.get(event.name, []):
            handler(event)
