class Twitter:

    def __init__(self):
        self.time = 0
        self.tweetmap = defaultdict(list)
        self.followmap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweetmap[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        heap = []

        users = self.followmap[userId] | {userId}

        for uid in users:
            if self.tweetmap[uid]:
                index = len(self.tweetmap[uid]) - 1
                time, tweetid = self.tweetmap[uid][index]

                heap.append((-time, tweetid, uid, index))

        heapq.heapify(heap)

        while heap and len(res) < 10:
            time, tweetid, uid, index = heapq.heappop(heap)

            res.append(tweetid)

            index -= 1

            if index >= 0:
                time, tweetId = self.tweetmap[uid][index]

                heapq.heappush(
                    heap, (-time, tweetId, uid, index)
                )

        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        self.followmap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followmap[followerId].discard(followeeId)