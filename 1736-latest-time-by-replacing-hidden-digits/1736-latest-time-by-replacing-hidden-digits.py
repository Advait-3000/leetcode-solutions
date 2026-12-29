class Solution:
    def maximumTime(self, time: str) -> str:
        if time[0]=="?":time="2"+time[1:] if time[1]=="?" or int(time[1])<4 else "1"+time[1:]
        if time[1]=="?":time=time[0]+"3"+time[2:] if time[0]=="2" else time[0]+"9"+time[2:]
        if time[3]=="?":time=time[:3]+"5"+time[-1]
        if time[4]=="?":time=time[:4]+"9"
        return time