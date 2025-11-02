from utils import Observer


class InputEngine(Observer):
    """Handles input events by identifying valid key bindings and then
    emmiting the respective event.
    """

    def __init__(
        self,
        keys,
        get_key_callback,
        get_combo_callback=None,
        special_keys_map=None
    ):
        """Setup the InputEngine instance.
        keys: dict<str, tuple<str, str|None>> - A dictionary of events
        as keys and valid key binds as the value, where the first value
        of the tuple is the first key and the second a second key.
        get_key_callback: Callable - Callable to be used to listen to
        key presses.
        get_combo_callback: Callable|None - Callable to be used to
        listen to a second key press to produce a combo. If none,
        get_key_callback is used instead.
        special_keys_map: dict<string, string|int> Used to map keys from how they are described
        in the keys argument to how it is actually given by the keys
        callbacks.
        """
        self._get_key = get_key_callback
        self._get_combo = get_combo_callback if get_combo_callback else get_key_callback

        self._keys = {}
        self._combo_keys = {}
        self._special_keys = special_keys_map if special_keys_map else {}

        for event, (key1, key2) in keys.items():
            key1 = self._convert_key(key1)
            if key2 is not None:
                key2 = self._convert_key(key2)
                if not key1 in self._combo_keys:
                    self._combo_keys[key1] = {}

                self._combo_keys[key1][key2] = event
            
            else:
                self._keys[key1] = event

    def _convert_key(self, key):
        """Preprosses a key to check if it needs to be mapped as a 
        special key and if it is a string, gets its unicode integer.
        key: str|int - The key to be converted.
        """
        mapped = self._special_keys.get(key, key)
        if isinstance(mapped, str):
            return ord(mapped)

        return mapped

    def process_input(self):
        """Method called each frame to check for key presses events.
        """
        input_key = self._get_key()

        if input_key in self._combo_keys:
            next_key = self._get_combo()

            if next_key in self._combo_keys[input_key]:
                self.notify(self._combo_keys[input_key][next_key])
                
                return

        if input_key in self._keys:
            self.notify(self._keys[input_key])

