# Brain Sim
## Description:
A program that simulates a simplified brain. The user can add and connect neurons and choose to stimulate a specific neuron. The program then displays which other neurons were stimulated. The neurons can be saved to and loaded from file.
### Neuron Class
This class represents a basic neuron and has the following attributes:
- `name`: A unique identifier for the speficic neuron
- `rmp`: This is the neurons resting membrane potential and the baseline it returns to after fireing. Set by default to -70 mV
- `threshold`: This is the membrane potential that needs to be reached for the neuron to fire. Set by default to -55 mV
- `peak`: The membrane protential reached after the neuron fires. This is what is passed the the surrounding neurons stimulate method. Set by defualt to 30 mV
- `current`: This is the current potential across the neurons membrane
- `coupling`: The coefficient representing how much membrane potetial is transferred across the synapse. Set by default to 10%
- `connected_neurons`: A list of all neurons connected to the axons of the current neuron. These are the neurons that should be stimulated if the current neuron fires.
- `stimulate(potential)`: Adds to the current potential
- `fire()`: Executes when the threshold is reached, stimulates connected neurons and prints that the neuron has fired
- `add_connected(neuron)`: Adds a connected neuron

For simplicity all synapses will be assumed to be electric synapses with the same coupling coefficient (set through the brain class)

### Brain Class
This represents a collection of neurons
- `name`: The brains name
- `neurons`: A list of all neurons contained in the brain
- `coupling`: The default coupling to apply to all neurons
- `add_neuron(name, rmp, threshold, peak)`: Adds a neuron to the list and checks that it has a unique name. Raises a value error if the name already exists
- `connect(A, B)`: Adds neuron B to the list of neurons connected to neuron A so that B can be stimulated by A. Where A and B are the names of the neurons
- `stimulate(name, potential)`: Stimulates a specific neuron with a given potential
- `display()`: Displays all neurons and their connections
- `find()`: Returns a neuron given its name

## Resources
- Synapses. (n.d.). St-Andrews.Ac.Uk. Retrieved December 4, 2026, from https://www.st-andrews.ac.uk/~wjh/neurosim/TutorialV5_3/Synapses.html#ElectricalSynapses
- Resting Membrane Potential. (n.d.). Lumenlearning.Com. Retrieved December 4, 2026, from https://courses.lumenlearning.com/wm-biology2/chapter/resting-membrane-potential/
- Action Potential. (n.d.). Lumenlearning.Com. Retrieved December 4, 2026, from https://courses.lumenlearning.com/wm-biology2/chapter/action-potential/
- Tutorial — NetworkX 3.7 documentation. (n.d.). Networkx.Org. Retrieved December 5, 2026, from https://networkx.org/documentation/stable/tutorial.html
- Interactive network visualizations — pyvis 0.1.3.1 documentation. (n.d.). Readthedocs.Io. Retrieved December 5, 2026, from https://pyvis.readthedocs.io/en/latest/
- GeeksforGeeks. (2021, January 22). How to make HTML files open in Chrome using Python? GeeksforGeeks. https://www.geeksforgeeks.org/python/how-to-make-html-files-open-in-chrome-using-python/
- pathlib — Object-oriented filesystem paths. (n.d.). Python Documentation. Retrieved December 5, 2026, from https://docs.python.org/3/library/pathlib.html
- GeeksforGeeks. (2020, September 22). Difference between “__eq__” VS “is” VS “==” in Python. GeeksforGeeks. https://www.geeksforgeeks.org/python/difference-between-__eq__-vs-is-vs-in-python/
