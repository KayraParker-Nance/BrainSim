from neuron import Neuron

class Brain:
    def __init__(self, name: str, coupling: float = 0.5):
        self._name = name
        self._neurons = set()
        self._coupling = coupling

    def __eq__(self, value):
        if isinstance(value, Brain):
            if self.name == value.name and self.coupling == value.coupling and self.neurons == value.neurons:
                return True
        return False

    def add_neuron(self, name: str, rmp: int = -70, threshold: int = -55, peak:int = 30) -> None:
        if(self.find(name) != None):
            raise ValueError("Name must be unique")

        neuron = Neuron(name, rmp, threshold, peak, self.coupling)
        self.neurons.add(neuron)

    def connect(self, A: str, B: str) -> None:
        neuron_A = self.find(A)
        neuron_B = self.find(B)

        if(neuron_A == None or neuron_B == None):
            raise ValueError

        neuron_A.add_connected(neuron_B)

    def stimulate(self, name: str, potential: int) -> None:
        neuron = self.find(name)
        if neuron == None:
            raise ValueError
        neuron.stimulate(potential)

    def display(self) -> None:
        print("Brain:", self.name)
        for neuron in sorted(self.neurons, key = lambda n: n.name):
            print("Neuron:", neuron.name)
            for connected in sorted(neuron.connected_neurons, key = lambda n: n.name):
                print("->",connected.name)
            print()

    def find(self, name: str) -> Neuron:
        for neuron in self.neurons:
            if(neuron.name == name):
                return neuron
        return None

    def reset(self) -> None:
        for neuron in self.neurons:
            neuron.fired = False

    @property
    def name(self) -> str:
        return self._name

    @property
    def neurons(self) -> set:
        return self._neurons

    @property
    def coupling(self) -> float:
        return self._coupling
