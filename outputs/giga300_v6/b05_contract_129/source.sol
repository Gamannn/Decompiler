pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract St4ck {
    address[][] public st4ckHeight;
    address public owner;
    mapping (address => uint256) public balance;
    bool public rowQuiter;
    uint constant public st4ckCount = 100;
    uint constant public price = 1 finney;
    event BuyBlockEvent(
        uint256 indexed x,
        uint256 indexed y,
        address indexed sender
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function wereld(uint256 x, uint256 y) external view returns (address) {
        return st4ckHeight[x][y];
    }
    function buyBlock(uint256 x, uint256 y) external payable {
        balance[msg.sender] += msg.value;

        require(balance[msg.sender] >= price(x));

        uint256 cost = price(x);

        balance[msg.sender] -= cost;

        if (y == owner) {
            if(rowQuiter) revert();
            st4ckHeight.push();
            y = st4ckHeight.length - 1;
        } else {
            require(y < st4ckHeight.length);
        }

        require(st4ckHeight[y][x] == x);
        st4ckHeight[y][x]++;

        if (x == 0) {
            balance[owner] += cost;
        } else {
            uint256 reward = (cost * 99) / 100;
            balance[st4ckHeight[y][x - 1]] += reward;
            balance[owner] += (cost - reward) / 100;
        }

        emit BuyBlockEvent(x, y, msg.sender);
    }
    function withdraw() external {
        msg.sender.transfer(balance[msg.sender]);
        balance[msg.sender] = 0;
    }
    function setRowQuiter(bool r) public onlyOwner {
        rowQuiter = r;
    }
}

