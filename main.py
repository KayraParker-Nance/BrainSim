from brain import Brain
import sys
import json
import networkx as nx
import pyvis
import pathlib
import webbrowser

def main():
    brains = []
    while True:
        print("1. Add brain")
        print("2. Load brain")
        print("3. View all brains")
        print("4. Exit")
        try:
            choice = int(input("What would you like to do? "))
        except ValueError:
            print("Please enter a number")
            continue
        match choice:
            case 1:
                handle_add(brains)
            case 2:
                filename = input("File name: ")
                brain = load_brain(filename)
                if(brain != None):
                    brains.append(brain)
                    print("Loaded from file.")
            case 3:
                handle_view(brains)
            case 4:
                sys.exit("Goodbye")
            case _: 
                print("Please select an option from the list")

def handle_add(brains: list) -> None:
    name = input("Name: ")
    coupling = input("Coupling coefficient (d for defualt): ")
    if(coupling == "d"):
        brains.append(add_brain(name))
    else:
        try:
            coupling = float(coupling)
        except ValueError:
            print("Coupling must be a float")
            return
        brains.append(add_brain_coupling(name, coupling))
    print("Brain added")

def handle_view(brains: list) -> None:
    while True:
        for i, brain in enumerate(brains):
            n = i+1
            print(str(n) + ".", brain.name)
        e = len(brains) + 1
        print(str(e) + ".", "Back to main menu")
        print(str(e+1) + ".", "Exit")
        try:
            display = int(input("Which brain would you like to open: "))
        except ValueError:
            print("Please enter a number")
            continue
        if display == e:
            break
        elif display == e+1:
            sys.exit("Goodbye")
        elif display > e + 1:
            print("Please select an option from the list")
            continue
        brain = brains[display - 1]
        view_brain(brain)


def view_brain(brain: Brain) -> None:
    while True:
        print("1. Display brain")
        print("2. Add neuron")
        print("3. Stimulate neuron")
        print("4. Connect neurons")
        print("5. Save brain")
        print("6. Back")
        print("7. Exit")
        try:
            num = int(input("What would you like to do? "))
        except ValueError:
            print("Please enter a number")
            continue
        match num:
            case 1:
                print("Displaying...")
                G = build_graph(brain)
                display_graph(G)
            case 2:
                try:
                    add_neuron(brain)
                except ValueError:
                    continue
            case 3:
                name = input("Name: ")
                try:
                    potential = int(input("Potential: "))
                except ValueError:
                    print("Potential must be a number")
                    continue
                try:
                    brain.stimulate(name, potential)
                    print("Displaying....")
                    display_graph(build_graph(brain))
                    brain.reset()
                except ValueError:
                    print("Neuron does not exists")
            case 4:
                A = input("Neuron A: ")
                B = input("Neuron B: ")
                try:
                    brain.connect(A, B)
                    print("Connected")
                except ValueError:
                    print("Name does not exist")
            case 5:
                filename = input("File name: ")
                save_brain(filename, brain)
                print("Brain saved.")
            case 6:
                break
            case 7:
                sys.exit("Goodbye")
            case _: 
                print("Please select an option from the list")

def add_neuron(brain: Brain) -> None:
    name = input("Name: ")
    rmp = input("Resting membrane potential (d for default): ")
    if(rmp == "d"):
        rmp = -70
    else:
        try:
            rmp = int(rmp)
        except ValueError:
            print("Resting membrane potential must be a number")
            raise ValueError
    threshold = input("Threshold (d for default): ")
    if(threshold == "d"):
        threshold = -55
    else:
        try:
            threshold = int(threshold)
        except ValueError:
            print("Threshold must be a number")
            raise ValueError
    peak = input("Peak (d for default): ")
    if(peak == "d"):
        peak = 30
    else:
        try:
            peak = int(peak)
        except ValueError:
            print("Peak must be a number")
            raise ValueError
    try:
        brain.add_neuron(name, rmp, threshold, peak)
    except ValueError:
        print("That name already exists")
        raise ValueError
    print("Neuron added")

def add_brain_coupling(name: str, coupling: float) -> Brain:
    return Brain(name, coupling)

def add_brain(name: str) -> Brain:
    return Brain(name)

def find_brain(name: str, brains: list) -> Brain:
    for brain in brains:
        if(brain.name == name):
            return brain
    return None

def load_brain(filename: str) -> Brain:
    try:
        with open(filename, "r") as file:
            brain_dict = json.load(file)
    except FileNotFoundError:
        print("File not found.")
        return None

    name = brain_dict["name"]
    coupling = brain_dict["coupling"]
    neurons = brain_dict["neurons"]

    brain = Brain(name, coupling)

    for neuron in neurons:
        brain.add_neuron(neuron["name"], neuron["rmp"], neuron["threshold"],neuron["peak"])

    for neuron in neurons:
        connected = neuron["connected_neurons"]
        for c in connected:
            try:
                brain.connect(neuron["name"], c)
            except ValueError:
                print("Invalid format")
                return None

    return brain

def save_brain(filename: str, brain: Brain) -> None:
    brain_dict = {}
    brain_dict["name"] = brain.name
    brain_dict["coupling"] = brain.coupling
    neurons = []

    for neuron in brain.neurons:
        neuron_dict = {}
        neuron_dict["name"] = neuron.name
        neuron_dict["rmp"] = neuron.rmp
        neuron_dict["threshold"] = neuron.threshold
        neuron_dict["peak"] = neuron.peak
        connected = []
        for c in neuron.connected_neurons:
            connected.append(c.name)
        neuron_dict["connected_neurons"] = connected
        neurons.append(neuron_dict)

    brain_dict["neurons"] = neurons

    with open(filename, "w") as file:
        json.dump(brain_dict, file, indent = 4)

def build_graph(brain: Brain) -> nx.Graph:
    G = nx.DiGraph()
    for neuron in brain.neurons:
        for connected in neuron.connected_neurons:
            G.add_edge(neuron, connected)

    return G

def display_graph(G: nx.Graph) -> None:
    graph = pyvis.network.Network(directed = True)

    for node in G.nodes():
        graph.add_node(node.name, label=node.name, title=f"RMP: {node.rmp}, Threshold: {node.threshold}, Peak: {node.peak}, Coupling: {node.coupling}", color="red" if node.fired == True else "blue")

    for node, connected in G.edges():
        graph.add_edge(node.name, connected.name)
    
    graph.write_html("output.html")
    file_path = pathlib.Path("output.html").resolve().as_uri()
    webbrowser.open_new_tab(file_path)


if __name__ == "__main__":
    main()
