from enum import Enum
import hashlib

class Direction(Enum):
    left = -1
    neutral = 0
    right = 1

    def __str__(self):
        return self.name


class State:
    _name: str
    
    def __init__(self, name: str):
        self._name = name
    
    def __str__(self):
        return self._name

class Transition:
    _from: State
    _to: State
    _read: str
    _write: str
    _move: Direction
    _bandi: int
    _ident: str

    def __init__(self, fromState: State, toState: State, readSymbol: str, writeSymbol: str, moveTo: Direction, bandIndex = 0):
        self._from = fromState
        self._to = toState
        self._read = readSymbol
        self._write = writeSymbol
        self._move = moveTo
        self._bandi = bandIndex

    def __str__(self):
        return f"transition from '{self._from}' to '{self._to}' - reading '{self._read}' - writing '{self._write}' - moving '{self._move}' - operating on band '{self._bandi}'"

class TM:
    _name: str
    _states: list[State]
    _inputAlphabet: list[str]
    _bandAlphabet: list[str]
    _start: State
    _end: list[State]
    _transitions: list[Transition]

    def __init__(self, name: str, states: list[State], inputAlphabet: list[str], bandAlphabet: list[str], start: State, end: list[State], transitions: list[Transition]):
        if not start in states:
            raise AttributeError("start state is not one of the given states")
        for st in end:
            if not st in states:
                raise AttributeError(f"{st.name} is not one of the given states")
        if not set(inputAlphabet) <= set(bandAlphabet):
            raise AttributeError("input alphabet has symbols that aren't in the band alphabet")
        self._name = name
        self._states = states
        self._inputAlphabet = inputAlphabet
        self._bandAlphabet = bandAlphabet
        self._start = start
        self._end = end
        self._transitions = transitions

class Band:
    _bands: list[list[str]]
    _count: int

    def __init__(self, count: int, inputWord: str | list[list[str]], prepareBand = False):
        self._count = count
        if type(inputWord) is list[list[str]] and len(inputWord) > count:
            raise AttributeError("more input words than bands were provided")
        if isinstance(inputWord, str):
            if count == 1:
                self._bands = [list(inputWord)]
            else:
                self._bands = [list(inputWord), []*(count-1)]
        else:
            self._bands = inputWord
        if prepareBand:
            self.bandPrepare()

    def bandPrepare(self):
        for b in self._bands:
            b.insert(0, '_')
            b.append('_')
        return
    
    def trimBlanks(self, band: list[str]):
        return band[0:len(band)] # TODO: logic

    def __str__(self):
        out = ""
        for b in range(self._count):
            out += str(b) + ": " + str(self.trimBlanks(self._bands[b])) + '\n'
        return out
    
    def copy(self):
        new_bands = [b.copy() for b in self._bands]
        return Band(self._count, new_bands)

    def prettyPrint(self):
        print("NOT IMPLEMENTED")
    
class Simulation:
    _tm: TM
    _band: Band
    _currState: State
    _currBandIndex: list[int]
    # let's see how many more member variables I'll need, I'm guessing 5
    _alreadyVisited: set[int]
    _prefix: int
    # oh wow, only two!

    def __init__(self, tm: TM, band: Band, alreadyVisited = None, bandIndices = None, prefix = 0):
        if not (((l := len(tm._transitions)) % (c:= band._count)) == 0):
            print(l, c)
            raise AttributeError()
        self._tm = tm
        self._band = band
        self._currState = tm._start
        if not bandIndices:
            self._currBandIndex = [1 for _ in range(band._count)]
        else:
            self._currBandIndex = bandIndices
        self._alreadyVisited = alreadyVisited if alreadyVisited is not None else set()
        self._prefix = prefix

    def newInstance(self, immediateTransition: list[Transition]):
        s = Simulation(self._tm, self._band.copy(), self._alreadyVisited, self._currBandIndex.copy(), prefix=self._prefix+4)
        s._currState = self._currState
        s.applyTransition(immediateTransition)
        s.start()
    
    def __str__(self):
        return "TM: {}\nbands: {}\nband at: {}\ncurr state: {}".format(self._tm._name, self._band._count, str(self._currBandIndex),self._currState._name)
    
    def applyTransition(self, transition: list[Transition]):
        for t in transition:
            print("{}{} {} → {} {} {} | {}".format(" "*self._prefix, t._from, t._read, t._to, t._write, t._move, t._bandi))
        for band, t in enumerate(transition):
            self._band._bands[band][self._currBandIndex[band]] = t._write
            newBandIndex = self._currBandIndex[band] + t._move.value
            if len(self._band._bands[band]) == newBandIndex:
                self._band._bands[band].append('_')
            if newBandIndex < 0:
                self._band._bands[band].insert(0, '_')
                newBandIndex += 1
            self._currBandIndex[band] = newBandIndex
        self._currState = transition[0]._to

    def start(self):
        endReason = None
        while self._currState not in self._tm._end:
            wannaRead = [b[self._currBandIndex[i]] for i, b in enumerate(self._band._bands)]
            candidateTransitions = []
            for t in range(0, len(self._tm._transitions), self._band._count):
                # find candidate transition(s)
                isCandidate = True
                for i in range(self._band._count):
                    if (self._tm._transitions[t+i]._read != wannaRead[i]) or (self._tm._transitions[t+i]._from != self._currState):
                        isCandidate = False
                        break
                if isCandidate:
                    candidateTransitions.append(t)
            if len(candidateTransitions) == 0:
                endReason = "Machine got stuck!"
                break
            if len(candidateTransitions) == 1:
                self.printSimState()
                c = candidateTransitions[0]
                hash = self.stateAndTransitionHash(self._tm._transitions[c:c+self._band._count])
                if hash in self._alreadyVisited:
                    endReason = "all paths already visited"
                    break
                else:
                    self._alreadyVisited.add(hash)
                self.applyTransition(self._tm._transitions[c:c+self._band._count])
                continue
            # split up
            pathEnds = []
            for c in candidateTransitions:
                self.printSimState()
                hash = self.stateAndTransitionHash(self._tm._transitions[c:c+self._band._count])
                if hash in self._alreadyVisited:
                    pathEnds.append(True)
                    continue
                else:
                    pathEnds.append(False)
                    self._alreadyVisited.add(hash)
                self.newInstance(self._tm._transitions[c:c+self._band._count])
            if all(pathEnds):
                endReason = "all paths already visited"
                break
        self.printSimState()
        if endReason:
            print(" "*self._prefix, endReason, sep="")
        return

    def printSimState(self):
        bandCounts = []
        for b in self._band._bands:
            bandCounts.append(len(b))
        longest = max(bandCounts)
        width = longest * 2 - 1
        import os
        try:
            terminalWidth = os.get_terminal_size().columns
        except:
            terminalWidth = 128
        print(" "*self._prefix, "─" * terminalWidth, sep='')
        print(" "*self._prefix, "state:", self._currState, sep='')
        for i, b in enumerate(self._band._bands):
            print(" "*self._prefix, "   ┌","─┬" * int(width/2), "─┐", sep='')
            print(" "*self._prefix, f"{i}: ", end='', sep='')
            for c in b:
                print("│", c, end='', sep='')
            if (tbc := bandCounts[i]) < longest:
                for l in range(longest - tbc):
                    print("│_", end='', sep='')
            print("│")
            print(" "*self._prefix, "   └", "─┴" * int(width/2), "─┘", sep='')
            bi = self._currBandIndex[i]
            print(" "*self._prefix, "   ", " "*(bi*2+1), "^", " "*(width-bi*2), sep="")
    
    def stateHash(self):
        h = str(self._band._bands) + str(self._currState) + str(self._currBandIndex)
        return hashlib.sha3_256(h.encode()).hexdigest()
    
    def stateAndTransitionHash(self, transition: list[Transition]):
        h = str(self._band._bands) + str(self._currState) + str(self._currBandIndex) + str([str(t) for t in transition])
        return hashlib.sha3_256(h.encode()).hexdigest()
        print(hashlib.sha3_256(h.encode()).hexdigest())