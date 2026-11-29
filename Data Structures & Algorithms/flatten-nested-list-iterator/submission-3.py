class NestedIterator:

    # def extract(self, thing):
    #     out = []

    #     for item in thing:
    #         if item.isInteger():
    #             out.append(item.getInteger())
    #         else:
    #             out.extend(self.extract(item.getList()))
    #     return out
        
    # def __init__(self, nestedList: List[NestedInteger]):
    #     self.nums = self.extract(nestedList)
    #     self.curr = 0

    # def next(self) -> int:
    #     # only called when another integer remains, guaranteed
    #     val = self.nums[self.curr]
    #     self.curr +=1
    #     return val

    # def hasNext(self) -> bool:
    #     return self.curr < len(self.nums)

    # EMPTY = object() # sentinel object

    # def extract(self, thing):
    #     for item in thing:
    #         if item.isInteger():
    #             yield item.getInteger()
    #         else:
    #             yield from self.extract(item.getList()) # unpacking yield

    # def __init__(self, nestedList: List[NestedInteger]):
    #     self.gen = self.extract(nestedList)
    #     self.buff = self.EMPTY # empty custom obj ? one-look-ahead buffer for hasNext?

    # def next(self) -> int:
    #     # only called when another integer remains, guaranteed by problem statement
    #     # but check nayway
    #     if not self.hasNext():
    #         raise StopIteration
    #     # use the buffer now since we just called self.hasNext()
    #     val = self.buff
    #     self.buff = self.EMPTY # Reset it
    #     return val

    # def hasNext(self) -> bool:
    #     # cant use len(self.nums) anymore, we dont unpack the whole self.nums

    #     if self.buff is self.EMPTY:
    #         # make sure hasNext is idempotent i.e. wont keep overwriting?
    #         self.buff = next(self.gen, self.EMPTY)
    #         # load up the buffer, future runs won't affect it
    #         if self.buff is self.EMPTY:
    #             return False
    #         else:
    #             return True
    #     return True

    EMPTY = object() # sentinel object

    def extract(self, thing):
        stack = list(reversed(thing))
        while stack:
            curr = stack.pop()
            if curr.isInteger():
                yield curr.getInteger()
            else:
                stack.extend(reversed(curr.getList()))

    def __init__(self, nestedList: List[NestedInteger]):
        self.gen = self.extract(nestedList)
        self.buff = self.EMPTY # empty custom obj ? one-look-ahead buffer for hasNext?

    def next(self) -> int:
        # only called when another integer remains, guaranteed by problem statement
        # but check nayway
        if not self.hasNext():
            raise StopIteration
        # use the buffer now since we just called self.hasNext()
        val = self.buff
        self.buff = self.EMPTY # Reset it
        return val

    def hasNext(self) -> bool:
        # cant use len(self.nums) anymore, we dont unpack the whole self.nums

        if self.buff is self.EMPTY:
            # make sure hasNext is idempotent i.e. wont keep overwriting?
            self.buff = next(self.gen, self.EMPTY)
            # load up the buffer, future runs won't affect it
            if self.buff is self.EMPTY:
                return False
            else:
                return True
        return True

