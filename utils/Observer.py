class Observer:
    """Allows to structure a system based on event emission and event
    handling removing dependency between methods and functions.
    """
    _subscribers = {}

    def subscribe(self, event, subscriber):
        """Includes a callable to listen to an event.
        event: str - The event the subscriber will listen to.
        subscriber: Callable - The callable to be included in an event.
        """
        if not event in self._subscribers:
            self._subscribers[event] = []

        self._subscribers[event].append(subscriber)
    
    def unsubscribe(self, event, subscriber):
        """Remove a subscriber from an event.
        event: str - The event the subscriber is subscribed to.
        subscriber: Callable - The callable to be removed from the event.
        """
        if event in self._subscribers:
            self._subscribers[event].remove(subscriber)

    def notify(self, event, *args, **kwargs):
        """Call all subscribed callables passing the arguments given to
        the notification.
        event: str - The event being notified.
        *args: any.
        **kwargs: any.
        """
        for subscriber in self._subscribers.get(event, []):
            subscriber(*args, **kwargs)

