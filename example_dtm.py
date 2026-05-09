from tm import *
q0 = State("q0")
q1 = State("q1")
q2 = State("q2")
q3 = State("q3")
q4 = State("q4")
q5 = State("q5")
qF = State("qF")

t0 = Transition(q0, q4, '0', '_', Direction.right)
t1 = Transition(q4, q4, '1', '1', Direction.right)
t2 = Transition(q4, q4, '0', '0', Direction.right)
t3 = Transition(q4, q5, '_', '_', Direction.left)
t4 = Transition(q5, q3, '0', '_', Direction.left)
t5 = Transition(q3, q3, '1', '1', Direction.left)
t6 = Transition(q3, q3, '0', '0', Direction.left)
t7 = Transition(q3, q0, '_', '_', Direction.right)
t8 = Transition(q0, q1, '1', '_', Direction.right)
t9 = Transition(q1, q1, '0', '0', Direction.right)
ta = Transition(q1, q1, '1', '1', Direction.right)
tb = Transition(q1, q2, '_', '_', Direction.left)
tc = Transition(q2, q3, '1', '_', Direction.left)
td = Transition(q0, qF, '_', '_', Direction.neutral)

states = [q0, q1, q2, q3, q4, q5, qF]
transitions = [t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,ta,tb,tc,td]

tm = TM("DTM", states, ['0', '1'], ['0', '1', '_'], q0, [qF], transitions)
band = Band(1, "1010110101", True)
s = Simulation(tm, band)
s.start()