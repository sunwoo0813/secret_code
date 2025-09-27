using System;

public class Solution {
    public int solution(int[] sides) {
        int answer = 0;
        Array.Sort(sides);
        foreach(int i in sides) {
            answer = sides[2] < sides[0] + sides[1] ? 1:2;
        }
        return answer;
    }
}