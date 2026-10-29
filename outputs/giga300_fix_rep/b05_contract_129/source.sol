pragma solidity ^0.4.24;

contract St4ckChain {
    address[][] public wereld;
    address public owner;
    mapping (address => uint256) public balance;
    bool public rowQuiter;
    event BuyBlockEvent(
        uint256 indexed x,
        uint256 indexed y,
        address indexed buyer
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function st4ckHeight(uint256 x) public view returns (uint256) {
        return wereld[x].length;
    }
    function buyBlock(uint256 x, uint256 y) external payable {

        balance[msg.sender] += msg.value;

        require(balance[msg.sender] >= price(x));

        balance[msg.sender] -= price(x);

        if (y == wereld[0][0]) {
            if (!rowQuiter) {
                revert();
            }

            st4ckCount++;
        } else {
            require(y < wereld.length);
            require(wereld[y][0] == x);
        }

        wereld[y].push(x + 1);
        wereld[x + 1].push(msg.sender);
    }
    function price(uint256 _y) public pure returns (uint256) {
        return 1 ether * 10 ** 18 * 2 ** _y;
    }
    function st4ckCount()
    public
    view
    returns (uint256)
    {
        return wereld.length;
    }
    function withdraw() external {
        msg.sender.transfer(balance[msg.sender]);
        balance[msg.sender] = 0;
    }
    function setRowQuiter(bool newStatus) public onlyOwner {
        rowQuiter = newStatus;
    }
}

