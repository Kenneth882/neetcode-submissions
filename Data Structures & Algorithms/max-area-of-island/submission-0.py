class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #this question is essitnally asking, find an island and then count the amount of land cells in that island, and the result should return the maximum amount of cells an island has
        Rows=len(grid)
        Columns=len(grid[0])
        area=0
        visited=set()
        def dfs(r,c):
            if r<0 or c<0 or r>=Rows or c>=Columns or (r,c) in visited or  grid[r][c]==0:
                return 0
            visited.add((r,c))
            
            return (1+ dfs(r+1,c)+
            dfs(r-1,c)+
            dfs(r,c+1)+
            dfs(r,c-1))





        for r in range(Rows):
            for c in range(Columns):
                if grid[r][c]==1:
                    curr=dfs(r,c)
                    area=max(area,curr)
        return area
        

