pragma solidity ^0.4.24;

contract MessageStore {
    address private _owner;
    uint256 public price;
    uint256 private _messageCount;
    mapping(uint256 => string) private messages;
    uint256 public messageCount;
    string private storage_;
    address private ownerAccount;
    event MessagePosted(address indexed sender, uint256 indexed id, string message);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    event OwnerWithdrawal(uint256 amount);

    function getMessages(uint256 id) external view returns (string) {
        return messages[id];
    }
    function storage_()
    public view returns (string) {
        return storage_;
    }
    function ownerAccount() public view returns (address) {
        return ownerAccount;
    }
    function ownerWithdraw() external {
        require(msg.sender == ownerAccount);

        uint256 amount = messageCount;
        messageCount = 0;
        ownerAccount.transfer(amount);
        emit OwnerWithdrawal(amount);
    }
    function buyMessage(string memory message) public payable {

        require(msg.value >= price);

        if(price > 1 ether){
            uint256 fee = safeSub(price, safeMul(20, price)/100);
            fee = safeDiv(fee, 2);
            ownerAccount.transfer(fee);
        }

        price = safeAdd(price, safeMul(price, 20)/100);
        _owner = msg.sender;
        emit MessagePosted(_owner, messageCount, message);
        messages[messageCount] = message;
        messageCount++;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(a == 0 || b == 0 || c == a * b);
        c = a * b;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        return a / b;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
}

