# Brain Sim
## Description:
BrainSim is a program that simulates a simplified brain. It allows the user to create multiple brains with different characteristics and compare the effects. The user can add neurons to each brain and connect neurons to one another. Neuron characteristics can also be specified and affect whether the neuron can be stimulated by a given potential. The user can then choose to stimulate a specific neuron to see the effect on the brain as a whole. The program displays which neurons fired because of the stimulation using an html file. The brains can be saved as JSON files and loaded for later usage.
### Neuron Class
This class represents a basic neuron and has the following attributes:
- `name`: A unique identifier for the specific neuron
- `rmp`: This is the neurons resting membrane potential and the baseline it returns to after firing. By default, it is set to -70 mV
- `threshold`: This is the membrane potential that needs to be reached for the neuron to fire. Set by default to -55 mV
- `peak`: The membrane potential reached after the neuron fires. This is what is passed the surrounding neurons stimulate method. Set by default to 30 mV
- `current`: This is the current potential across the neuron’s membrane
- `coupling`: The coefficient representing how much membrane potential is transferred across the synapse. Set by default to 70%
- `connected_neurons`: A list of all neurons connected to the current neuron. These are the neurons that should be stimulated if the current neuron fires.
- `fired`: A Boolean value indicating if a neuron has fired in the current simulation. This is used to decide the neurons colour when displaying.
- `stimulate(potential)`: Adds to the current potential and checks if the threshold has been reached. If the threshold is reached the neuron fires.
- `fire()`: Executes when the threshold is reached, stimulates connected neurons and sets fired to true.
- `add_connected(neuron)`: Adds a connected neuron

For simplicity all synapses will be assumed to be electric synapses with the same coupling coefficient (set through the brain class)

### Brain Class
This represents a collection of neurons
- `name`: The brains name
- `neurons`: A list of all neurons contained in the brain
- `coupling`: The default coupling coefficient to apply to all neurons
- `add_neuron(name, rmp, threshold, peak)`: Adds a neuron to the list and checks that it has a unique name. Raises a value error if the name already exists
- `connect(A, B)`: Adds neuron B to the list of neurons connected to neuron A so that B can be stimulated by neuron A. Where A and B are the names of the neurons. Raises a Value Error if either neuron does not exist.
- `stimulate(name, potential)`: Stimulates a specific neuron with a given potential. Raises a Value Error if the neuron does not exist.
- `display()`: Displays all neurons and their connections
- `find()`: Returns a neuron given its name or None if the neuron does not exist
- `reset()`: Resets the fired attribute of all neurons to false after a simulation has been run

## Resources
- Synapses. (n.d.). St-Andrews.Ac.Uk. Retrieved December 4, 2026, from https://www.st-andrews.ac.uk/~wjh/neurosim/TutorialV5_3/Synapses.html#ElectricalSynapses
- Resting Membrane Potential. (n.d.). Lumenlearning.Com. Retrieved December 4, 2026, from https://courses.lumenlearning.com/wm-biology2/chapter/resting-membrane-potential/
- Action Potential. (n.d.). Lumenlearning.Com. Retrieved December 4, 2026, from https://courses.lumenlearning.com/wm-biology2/chapter/action-potential/
- Tutorial — NetworkX 3.7 documentation. (n.d.). Networkx.Org. Retrieved December 5, 2026, from https://networkx.org/documentation/stable/tutorial.html
- Interactive network visualizations — pyvis 0.1.3.1 documentation. (n.d.). Readthedocs.Io. Retrieved December 5, 2026, from https://pyvis.readthedocs.io/en/latest/
- GeeksforGeeks. (2021, January 22). How to make HTML files open in Chrome using Python? GeeksforGeeks. https://www.geeksforgeeks.org/python/how-to-make-html-files-open-in-chrome-using-python/
- pathlib — Object-oriented filesystem paths. (n.d.). Python Documentation. Retrieved December 5, 2026, from https://docs.python.org/3/library/pathlib.html
- GeeksforGeeks. (2020, September 22). Difference between “__eq__” VS “is” VS “==” in Python. GeeksforGeeks. https://www.geeksforgeeks.org/python/difference-between-__eq__-vs-is-vs-in-python/
