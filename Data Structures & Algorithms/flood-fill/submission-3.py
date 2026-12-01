class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        old_color = image[sr][sc]

        if old_color == color:
             return image

        total_rows = len(image)
        total_cols = len(image[0])

        def paint(row, col):
            off_the_grid = row < 0 or col < 0 or row >= total_rows or col >= total_cols
            not_old_color = off_the_grid or image[row][col] != old_color
            if off_the_grid:
                return 
            if not_old_color:
                return
            image[row][col] = color   
            paint(row + 1, col)
            paint(row, col + 1)
            paint(row - 1, col)
            paint(row, col - 1)
        paint(sr, sc)
        return image    
        
            
         
        
         