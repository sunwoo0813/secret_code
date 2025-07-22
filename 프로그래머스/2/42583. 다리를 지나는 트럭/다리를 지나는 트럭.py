def solution(bridge_length, weight, truck_weights):
    time = 0 # 지나가는 시간
    bridge = [0] * bridge_length # 다리의 길이. 다리 위에 트럭이 어딜 지나가는지 표현.
    current_weight = 0

    while bridge:
        time += 1
        current_weight -= bridge.pop(0) # 한칸씩 앞으로 간다는 의미

        if truck_weights:
            if current_weight + truck_weights[0] <= weight: # 트럭이 올라올 수 있는지 확인
                truck = truck_weights.pop(0)
                bridge.append(truck)
                current_weight += truck
            else:
                bridge.append(0)

    return time
