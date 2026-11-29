class NestedIterator:

    def extract(self, thing):
        out = []

        for item in thing:
            if item.isInteger():
                out.append(item.getInteger())
            else:
                out.extend(self.extract(item.getList()))
        return out
        
    def __init__(self, nestedList: List[NestedInteger]):
        self.nums = self.extract(nestedList)
        self.curr = 0

    def next(self) -> int:
        # only called when another integer remains, guaranteed
        val = self.nums[self.curr]
        self.curr +=1
        return val

    def hasNext(self) -> bool:
        return self.curr < len(self.nums)
