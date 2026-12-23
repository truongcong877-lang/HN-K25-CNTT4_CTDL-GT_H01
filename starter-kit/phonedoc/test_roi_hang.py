from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    for ma in ["BH01", "BH02", "BH03"]:
        q.enqueue(ma)

    assert q.roi_hang("BH03") is True
    assert q.to_list() == ["BH01", "BH02"]
    assert q.size() == 2
    assert q.tail.value == "BH02"
    assert q.tail.next is None

    # enqueue tiếp phải nối đúng sau tail mới
    q.enqueue("BH04")
    assert q.to_list() == ["BH01", "BH02", "BH04"]
    assert q.size() == 3
    assert q.tail.value == "BH04"
    assert q.tail.next is None


def test_roi_may_dau_hang():
    q = LinkedQueue()
    for ma in ["BH01", "BH02", "BH03"]:
        q.enqueue(ma)

    assert q.roi_hang("BH01") is True
    assert q.to_list() == ["BH02", "BH03"]
    assert q.size() == 2
    assert q.head.value == "BH02"
    assert q.tail.value == "BH03"

    # dequeue tiếp vẫn đúng thứ tự FIFO
    assert q.dequeue() == "BH02"
    assert q.dequeue() == "BH03"
    assert q.size() == 0
    assert q.to_list() == []
    assert q.head is None
    assert q.tail is None
