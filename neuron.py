class Neuron:
    def __init__(self, name: string, rmp: int = -70, threshold: int = -55, peak:int = 30, coupling: float = 0.1):
        self._name = name
        self._rmp = rmp
        self._threshold = threshold
        self._peak = peak
        self._current = rmp
        self._coupling = coupling
        self._connected_neurons = set()
        self._fired = False

    def stimulate(self, potential: int):
        self.current = self.current + (self.coupling * potential)

        if(self.current >= self.threshold):
            self.current = self.rmp
            self.fire()

    def fire(self):
        self.fired = True
        for neuron in sorted(self.connected_neurons, key = lambda n: n.name):
            neuron.stimulate(self.peak)

    def add_connected(self, neuron: Neuron):
        self.connected_neurons.add(neuron)

    @property
    def name(self):
        return self._name

    @property
    def rmp(self):
        return self._rmp

    @property
    def threshold(self):
        return self._threshold

    @property
    def peak(self):
        return self._peak

    @property
    def current(self):
        return self._current

    @current.setter
    def current(self, new_value):
        self._current = new_value

    @property
    def coupling(self):
        return self._coupling

    @property
    def connected_neurons(self):
        return self._connected_neurons

    @property
    def fired(self):
        return self._fired

    @fired.setter
    def fired(self, new_value):
        self._fired = new_value
