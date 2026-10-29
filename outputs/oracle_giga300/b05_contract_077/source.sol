pragma solidity ^0.4.24;

contract Ethpen {
    address private _owner;
    mapping (address => mapping (bytes32 =>uint)) public paidAmount;
    mapping (address => uint) public balances;
    uint8 public feeRate;
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    event PayForUrl(address _from, address _creator, string _url, uint amount);
    event Withdraw(address _from, uint amount);
    modifier onlyOwner() {
        require(isOwner());
        _;
    }

    function setFeeRate (uint8 _feeRate)public onlyOwner{
        require(_feeRate < feeRate, "Cannot raise fee rate");
        feeRate = _feeRate;
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(_owner, address(0));
        _owner = address(0);
    }
    function owner() public view returns(address) {
        return _owner;
    }
    function isOwner() public view returns(bool) {
        return msg.sender == _owner;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
    function withdraw() public{
        uint balance = balances[msg.sender];
        require(balance > 0, "Balance must be greater than zero");
        balances[msg.sender] = 0;
        msg.sender.transfer(balance);
        emit Withdraw(msg.sender, balance);
    }
    function payForUrl(address _creator,string _url) public payable {
        uint fee = (msg.value * feeRate) / 100;
        balances[owner()] += fee;
        balances[_creator] += msg.value - fee;
        paidAmount[msg.sender][keccak256(_url)] += msg.value;
        emit PayForUrl(msg.sender,_creator,_url,msg.value);
    }
}

