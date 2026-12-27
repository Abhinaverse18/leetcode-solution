class Solution {
public:
    vector<vector<string>> findDuplicate(vector<string>& paths) {
        unordered_map<string, vector<string>> content;

        for (const string& entry : paths) {
            stringstream ss(entry);
            string dir, file;
            ss >> dir;

            while (ss >> file) {
                int pos = file.find('(');
                string name = file.substr(0, pos);
                string data = file.substr(pos + 1, file.size() - pos - 2);
                content[data].push_back(dir + "/" + name);
            }
        }

        vector<vector<string>> result;
        for (auto& [data, files] : content) {
            if (files.size() > 1) result.push_back(files);
        }

        return result;
    }
};