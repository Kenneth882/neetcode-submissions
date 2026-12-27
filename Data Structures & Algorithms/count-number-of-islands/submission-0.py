class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # i think the trick for this problem is simple
        #if its a zero then skip this grid value complettly until a one is
        #found
        #if a one is found then apply reccursion or traversal calls
        #if its a one and it has nowhere to go then its an island and one gets appened
        #DO this until we get to end
        #each call can be given a true or False value so if everything returned is True add 1 

        Row=len(grid)
        Column=len(grid[0])
        #where does visited go for dfs?
        #i think it goes on outside and then u remove specifc value when backtracking back, nvm i think in this problem we dont remove anything from visited store since every value in the visited is alr in that specific island 
        visited=set()
        count=0
        
        def dfs(r,c):
            if ( r<0 or c<0 or r>=Row or c>=Column 
            or (r,c) in visited or grid[r][c]=="0") : #do something,return something
            #indicating to not continue this route i think probably do a
            #while loop or something till a 1 is found
            #if its not found then just return 0 to count
                return 
            visited.add((r,c))
#here if there is no where to go then increment result and keep going somewhere else where there is a 0 to find other ones
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)
           
        for r in range(Row):
            for c in range(Column):
                if grid[r][c]=="1" and (r, c) not in visited:
                    dfs(r,c)
                    count+=1
                

        return count




