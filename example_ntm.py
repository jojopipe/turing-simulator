from tm import *

def main():
    q0 = State("q0")
    q1 = State("q1")
    q2 = State("q2")
    qF = State("qF")

    # y = {0, 1}
    # x = {0, 1, _}

    t00 = Transition(q0, q0, '0', '_', Direction.right, 0)
    t01 = Transition(q0, q0, '_', '0', Direction.right, 1)
    t10 = Transition(q0, q0, '1', '_', Direction.right, 0)
    t11 = Transition(q0, q0, '_', '1', Direction.right, 1)

    t20 = Transition(q0, q1, '0', '0', Direction.neutral, 0)
    t3 = Transition(q0, q1, '_', '_', Direction.left, 1)
    t21 = Transition(q0, q1, '1', '1', Direction.neutral, 0)
    t3 = Transition(q0, q1, '_', '_', Direction.left, 1)
    t22 = Transition(q0, q1, '_', '_', Direction.neutral, 0)
    t3 = Transition(q0, q1, '_', '_', Direction.left, 1)

    t41 = Transition(q1, q1, '0', '0', Direction.neutral, 0)
    t51 = Transition(q1, q1, '0', '0', Direction.left, 1)
    t42 = Transition(q1, q1, '1', '1', Direction.neutral, 0)
    t52 = Transition(q1, q1, '0', '0', Direction.left, 1)
    t43 = Transition(q1, q1, '_', '_', Direction.neutral, 0)
    t53 = Transition(q1, q1, '0', '0', Direction.left, 1)
    t44 = Transition(q1, q1, '0', '0', Direction.neutral, 0)
    t54 = Transition(q1, q1, '1', '1', Direction.left, 1)
    t45 = Transition(q1, q1, '1', '1', Direction.neutral, 0)
    t55 = Transition(q1, q1, '1', '1', Direction.left, 1)
    t46 = Transition(q1, q1, '_', '_', Direction.neutral, 0)
    t56 = Transition(q1, q1, '1', '1', Direction.left, 1)

    t60 = Transition(q1, q2, '0', '0', Direction.neutral, 0)
    t7 = Transition(q1, q2, '_', '_', Direction.right, 1)
    t61 = Transition(q1, q2, '1', '1', Direction.neutral, 0)
    t7 = Transition(q1, q2, '_', '_', Direction.right, 1)
    t62 = Transition(q1, q2, '_', '_', Direction.neutral, 0)
    t7 = Transition(q1, q2, '_', '_', Direction.right, 1)

    t80 = Transition(q2, q2, '0', '0', Direction.right, 0)
    t90 = Transition(q2, q2, '0', '0', Direction.right, 1)
    t81 = Transition(q2, q2, '1', '1', Direction.right, 0)
    t91 = Transition(q2, q2, '1', '1', Direction.right, 1)

    ta = Transition(q2, qF, '_', '_', Direction.neutral, 0)
    tb = Transition(q2, qF, '_', '_', Direction.neutral, 1)

    myStates = [q0, q1, q2, qF]
    myTransitions = [t00,t01,t10,t11,t20,t3,t21,t3,t22,t3,t41,t51,t42,t52,t43,t53,t44,t54,t45,t55,t46,t56,t60,t7,t61,t7,t62,t7,t80,t90,t81,t91,ta,tb]

    myTM = TM("M", myStates, ['0', '1'], ['0', '1', '_'], q0, [qF], myTransitions)
    inputWord = "0101"
    # {w.w | w € {0,1}*}
    myBand = Band(2, inputWord, True)
    mySim = Simulation(myTM, myBand)
    mySim.start()
    return

if __name__ == "__main__":
    
    main()