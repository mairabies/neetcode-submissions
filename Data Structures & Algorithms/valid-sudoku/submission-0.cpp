class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        unordered_map<int, unordered_set<char>> rows;       // row, respective set of numbers
        unordered_map<int, unordered_set<char>> cols;       // col, respective set of numbers

        map<pair<int, int>, unordered_set<char>> box;       // index of box, set of numbers

        for (int r = 0; r < board.size(); ++r) {
            for (int c = 0; c < board[0].size(); ++c) {
                if (board[r][c] == '.') {
                    continue;
                }

                pair<int, int> boxIndex = {r / 3, c / 3};

                if (rows[r].count(board[r][c]) || cols[c].count(board[r][c]) || box[boxIndex].count(board[r][c])) {
                    return false;
                }
                
                rows[r].insert(board[r][c]);
                cols[c].insert(board[r][c]);
                box[boxIndex].insert(board[r][c]);
            } 
        }

        return true;

       // check row,
       // check col
       // check 3 x 3 grid ...how??
    }
};
