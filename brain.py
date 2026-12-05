from neuron import Neuron

class Brain:
    def __init__(self, name, coupling = 0.5):
        self._name = name
        self._neurons = []
        self._coupling = coupling

    def add_neuron(self, name, rmp: int = -70, threshold: int = -55, peak:int = 30):
        if(self.find(name) != None):
            raise ValueError("Name must be unique")

        neuron = Neuron(name, rmp, threshold, peak, self.coupling)
        self.neurons.append(neuron)

    def connect(self, A, B):
        neuron_A = self.find(A)
        neuron_B = self.find(B)

        neuron_A.add_connected(neuron_B)

    def stimulate(self, name, potential: int):
        neuron = self.find(name)
        neuron.stimulate(potential)

    def display(self):
        print("Brain:", self.name)
        for neuron in sorted(self.neurons, key = lambda n: n.name):
            print("Neuron:", neuron.name)
            for connected in sorted(neuron.connected_neurons, key = lambda n: n.name):
                print("->",connected.name)
            print()

    def find(self, name):
        for neuron in self.neurons:
            if(neuron.name == name):
                return neuron
        return None

    def reset(self):
        for neuron in self.neurons:
            neuron.fired = False

    @property
    def name(self):
        return self._name

    @property
    def neurons(self):
        return self._neurons

    @property
    def coupling(self):
        return self._coupling
