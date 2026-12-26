class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0] == 1:
            return -1
        visited=set()
        queue=deque()
        Row=len(grid)
        Column=len(grid[0])
        queue.append((0,0))
        visited.add((0,0))
        length=1
        neighbors = [[0,1],[0,-1],[1,0],[-1,0],[1,1],[1,-1],[-1,1],[-1,-1]]
        while len(queue)>0:
            #want to check if current val is last
            for i in range(len(queue)):
                r,c=queue.popleft()
                if r==Row-1 and c ==Column-1:
                    return length

                for dr,dc in neighbors:
                #base cases
                    """
                    if dr<0 or if dc<0
                    also if they are greater so if dr>=ROW or dc>=COLUMN 
                    also if the current value is already in visited,
                    if the value is 1 then it cannot be accesed so   
                    we dont visit that either       
                    """
                    if ((r+dr)<0 or (c+dc)<0 or (r+dr)==Row or (c+dc)==Column or grid[r+dr][c+dc]==1 
                        or (r+dr,c+dc) in visited):
                        continue 
                    visited.add((r+dr,c+dc))
                    queue.append((r+dr,c+dc))
            length+=1
               
        return -1
            