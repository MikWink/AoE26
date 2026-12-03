#include <map>
#include <iostream>
#include <stdio.h>
#include <utils.h>

using namespace std;

namespace day1 {
    int part1(){
        list<string> input = utils::get_input_from_file("day1.txt");

        map<int, int> packages;

        for (auto line : input) {
            
            int id = stoi(line);
            if(packages.find(id) == packages.end()){
                packages[id] = 1;
            } else {
                packages[id] = packages[id] + 1;
            }
        }

        multimap<int, int> flipped;
        for (auto package : packages){
            flipped.insert(pair<int,int>(package.second,package.first));
        }

        map<int, int>::reverse_iterator it = flipped.rbegin();

        int res = 1;

        for(int i = 0; i < 3; i++){
            res = res * it->second;
            it++;
        }


        return(res);
    }

    int part2(){
        list<string> input = utils::get_input_from_file("day1.txt");

        map<int, int> packages;

        for (auto line : input) {
            
            int id = stoi(line);
            if(packages.find(id) == packages.end()){
                packages[id] = 1;
            } else {
                packages[id] = packages[id] + 1;
            }
        }

        multimap<int, int> flipped;
        for (auto package : packages){
            flipped.insert(pair<int,int>(package.second,package.first));
        }

        map<int, int>::iterator it = flipped.begin();

        int res = 1;

        for(int i = 0; i < 3; i++){
            res = res * it->second;
            it++;
        }


        return(res);
    }
}