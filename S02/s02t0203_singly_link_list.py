# Importando clase Node
from s02t0201_linked_list import Node

# Creando la clase de una lista enlazada
class SinglyList:

    # Constructor
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    #Busqueda de datos en la lista
    def search(self, data):

        for value in self.head.iter():
            if value.lower() == data.lower():
                return value

        return None

    # Método de inserción de nodo en la lista
    def append(self, data):

        # Creo el nodo cada que se inserta un dato
        new_node = Node(data)

        # Si hay un tail, el nuevo nodo pasa a ser el nuevo tail
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node

        # Si no hay tail
        else:
            self.head = new_node
            self.tail = new_node

        # Se incrementa size en 1
        self.size += 1

    # Insertando en posicion intermedia
    # [A->B->C]
    # [1 2 3]
    # size = 3

    def append_at_location(self, data, index):

        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        #crear un nuevo nodo
        new_node = Node(data)

        #Insertar al inicio 
        if index == 1:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            # incremento en 1 el tamaño
            self.size += 1
            return

        #Creando variables del control para las inserciones intermedias
        current = self.head
        prev = None
        position = 1

        #Traversal (REcorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        #Llegando a la posicion estoy al final ?
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Si llegamos a una posicio intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1
    #Borrando el primer elemento de la lista
    def delete_first_node(self):
        #Esta la lista vacia
        if self.head is None:
            print("lista vacia,¡No se puede eliminar nodo!")
            return None
        deleted_data = self.head.data
        self.head = self.head.next
        #quedo la lista vacia ahora ?
        if self.head is None:
            self.tail=None
        #Actualizando la propiedad size
        self.size -=1
        #retornamos el dato del nodo q borramos 
        return deleted_data
    #borrando ultimo elemento de la lista 
    def delete_last_node(self):
        #Si la lista esta vacia no se puede borrar 
        if self.head is None:
           print("lista vacia,¡No se puede eliminar  ultimo nodo!")
           return None
        #si la lista solo tiene un elemento 
        if self.head.next is None:
            deleted_data = self.head.data
            self.head = None
            self.tail = None
            self.size -=1
            return deleted_data
        #Cuando la lista tiene mas de un  nodo
        current = self.head
        while current.next.next:
            current = current.next
            deleted_data = current.next.data
            current.next = None
            self.tail = current
            self.size -=1 
            return deleted_data
        #TODO

    def print_list(self):

        current = self.head

        while current:
            print(current.data)
            current = current.next


# Función principal
def main():

    # Creando una instancia de una lista enlazada
    my_list = SinglyList()

    # Agregando elementos a la lista
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")

    # Recorrer la lista
    my_list.print_list()

    print("\n--- Insertando dato intermedio ---")

    my_list.append_at_location("Salt", 2)

    my_list.print_list()

    # probando la funcion de busqueda
    data_to_search = ["salt", "pepper", "sugar"]

    for data in data_to_search:

        found_value = my_list.search(data)

        if found_value:
            print(f"⭐ Se encontro en la lista: {found_value}")
        else:
            print(f"😡 El elemento no encontrado: {data}")


# Evaluo el valor de __name__
if __name__ == "__main__":
    main()
