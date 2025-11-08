# Copyright 2023, Oliver S. Schneider
# Copyright 2013, Michael H. Goldwasser
#
# Adapted from the Dynamic Array object, which was
# developed for use with the book:
#
#    Data Structures and Algorithms in Python
#    Michael T. Goodrich, Roberto Tamassia, and Michael H. Goldwasser
#    John Wiley & Sons, 2013
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

# Alexandre Dufresne-Nappert
# 20948586
# Assignment 2 : Dodgeball Manager
# Nov 07 2025
# My Implementation of the LinkedList class for Assignment 2
# You can use this class as a substitution for the ArrayList in different programs or for the DodgeballManager
# class, it provides some time complexity improvements for certain operations, while having
# tradeoffs for others.
# You can use the LinkedLists Sort function to have a quicker Sort using QuickSort for
# more efficient functionality

class ListNode:
    """A node in a linked list"""

    def __init__(self, data, next=None):
        """Constructor"""
        self.data = data
        self.next = next


class LinkedList:
    """LinkedList
    A simplified List implemented using linked nodes.
    Uses explicit "get" and "set" functions rather
    than sequence indexing notation.
    """

    def __init__(self):
        """Create an empty list."""

        # Cache the first and last node and length of the list
        self._first: ListNode = None
        self._last: ListNode = None
        self._length: int = 0

    ###################
    #    Accessors    #
    ###################

    def length(self) -> int:
        """Return number of elements stored in the array."""
        return self._length

    def contains(self, value, map_to_key=lambda x: x) -> bool:
        """contains
        Returns True if value is in the list, False otherwise

        map_to_key: an optional mapping function from the stored
          object type to the key to compare with.
        """
        current = self._first

        while current is not None:
            if map_to_key(current.data) == value:
                return True

            current = current.next

        return False

    def find_index_byvalue(self, value, map_to_key=lambda x: x) -> int:
        """find_index_byvalue
        Returns the first index of value, or -1 if not found

        value: the value to find as an object,
          or the key to compare to (if using map_to_key)

        map_to_key: an optional mapping function from the stored
          object type to the key to compare with.
        """

        index = 0
        current = self._first

        while current is not None:
            if map_to_key(current.data) == value:
                return index
            current = current.next
            index += 1

        return -1

    def get(self, k: int) -> object:
        """Return element at index k."""

        if k < 0 or k >= self._length:
            raise IndexError(
                "Index must be positive and smaller than the length of the List"
            )

        current = self._get_node_k(k)

        return current.data

    ##################
    #    Mutators    #
    ##################

    def _get_node_k(self, k):
        """Optional private helper function"""

        if k == 0:
            return self._first

        if k == self.length() - 1:
            return self._last

        current = self._first

        for i in range(k):
            current = current.next

        return current

    def set(self, k, value):
        """Set element at index k"""

        if k < 0 or k >= self._length:
            raise IndexError(
                "Index k must be positive and smaller than the length of the List"
            )

        current = self._get_node_k(k)

        current.data = value

    def append(self, obj):
        """Add object to end of the array."""
        new_node = ListNode(obj)

        if self._first is None:
            self._first = new_node
            self._last = new_node
        else:
            self._last.next = new_node
            self._last = new_node

        self._length += 1

    def insert(self, k, value):
        """Insert value at index k, shifting subsequent values rightward."""

        if k < 0 or k > self._length:
            raise IndexError(
                "Index k must be positive and smaller than the length of the List"
            )

        new_node = ListNode(value)

        if k == 0:
            new_node.next = self._first
            self._first = new_node
            if self.length() == 0:
                self._last = new_node
        elif k == self.length():
            self._last.next = new_node
            self._last = new_node
        else:
            current = self._get_node_k(k - 1)
            new_node.next = current.next
            current.next = new_node

        self._length += 1

    def remove(self, k: int) -> object:
        """Remove the value at index k, returning it"""

        if k < 0 or k >= self._length:
            raise IndexError(
                "Index k must be positive and smaller than the length of the List"
            )

        if k == 0:
            current = self._get_node_k(k)
            self._first = current.next
            self._length -= 1
            return current.data
        elif k == self.length() - 1:
            before = self._get_node_k(k - 1)
            current = before.next
            self._last = before
            self._length -= 1
            return current.data
        else:
            before = self._get_node_k(k - 1)
            current = before.next
            before.next = current.next
            self._length -= 1
            return current.data

    #################
    #    Sorting    #
    #################

    def _swap(self, i: int, j: int):
        """_swap
        Optional private helper function to swap two objects in place.
        Intended to help with sorting algorithms
        """
        temporary = self.get(i)
        self.set(i, self.get(j))
        self.set(j, temporary)

    def sort(self, map_to_key=lambda x: x, descending=False):
        """sort
        Sorts the list in-place using <TODO> algorithm.
        Default is to sort in ascending order.

        map_to_key: an optional mapping function from the stored
          object type to the key to sort by with.

        descending: an optional boolean to declare if the sort
        should be descending rather than ascending.
        """

        if self.length() <= 1:
            return

        head, tail = self._quick_sort_nodes(self._first, map_to_key, descending)
        self._first = head
        self._last = tail

    def _quick_sort_nodes(
        self, head: ListNode, map_to_key=lambda x: x, descending=False
    ):
        """Recursive Private Helper function for Quicksort.

        head : The head ListNode to quick sort

        map_to_key: an optional mapping function from the stored
          object type to the key to sort by with.

        Returns:
          head - head of the quicksort
          tail - tail of the quicksort
        """

        # Base Case
        if head is None or head.next is None:
            return head, head

        # Recursive Case
        # Cache the pivot value
        pivot_value = map_to_key(head.data)

        # Pick the head as the pivot
        current = head

        # Initialize "sub lists" of nodes made up of tupples
        less: (ListNode, ListNode) = (None, None)
        equal: (ListNode, ListNode) = (None, None)
        greater: (ListNode, ListNode) = (None, None)

        # Crawl through the current quicksort list
        while current is not None:

            # Cache the next Node and isolate the current node
            next_node = current.next
            current.next = None

            # Cache the current nodes value
            value = map_to_key(current.data)

            # Determine which list the current node should be added to
            if value < pivot_value:
                less = self._add_to_sub_list(less, current)
            elif value > pivot_value:
                greater = self._add_to_sub_list(greater, current)
            else:
                equal = self._add_to_sub_list(equal, current)

            current = next_node

        # Quicksort the Less Sublist
        if less[0] is not None:
            less = self._quick_sort_nodes(less[0], map_to_key, descending)

        # Quicksort the Greater Sublist
        if greater[0] is not None:
            greater = self._quick_sort_nodes(greater[0], map_to_key, descending)

        # Return head and tail node in descending or ascending order
        if descending:
            return self._combine_lists(greater, self._combine_lists(equal, less))
        else:
            return self._combine_lists(self._combine_lists(less, equal), greater)

    def _add_to_sub_list(self, head_and_tail: (ListNode, ListNode), node: ListNode):
        """Add a Node to a the passed sublist
        
        head_and_tail : The sublists head and tail ListNode stored in a tuple
        
        node : The ListNode to add to the sublist
        
        Returns:
            tuple with the new Head and Tail ListNodes
        """
        head, tail = head_and_tail
        node.next = None
        if head is None:
            head = node
            tail = head
        else:
            tail.next = node
            tail = tail.next

        return head, tail

    def _combine_lists(self, A: (ListNode, ListNode), B: (ListNode, ListNode)):
        """Combines 2 sublists together by connecting the Tail and Head node together
        
        A : First Sublist to combine
        
        B : Second Sublist to combine
        
        Returns :
            tuple with the new Head and Tail ListNodes
        """

        A_head, A_tail = A
        B_head, B_tail = B

        if A_head is None:
            return B_head, B_tail

        if B_head is None:
            return A_head, A_tail

        A_tail.next = B_head

        return A_head, B_tail
