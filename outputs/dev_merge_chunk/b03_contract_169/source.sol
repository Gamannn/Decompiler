pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC223ReceivingContract {

    function tokenFallback(address _from, uint256 _value, bytes _data) public returns (bool);

}

contract EtherToken {
    string public name = "Ether Token";
    uint8 public decimals = 0;
    string public symbol = "ETH";
    address public _owner;
    address public dev;
    uint256 constant private MAX_UINT256 =
    0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF;
    uint256 public _totalSupply = 0;
    uint256 public tokens = 0;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint numwords) {
        assert(msg.data.length == numwords * 32 + 4);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newTokens) public onlyOwner {
        tokens = SafeMath.add(tokens,newTokens);
    }
    function changeOwner(address newOwner) public onlyOwner {
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {
        bytes memory empty;
        _transfer(_msgSender(), _to, _value, empty);
    }
    function _msgSender() internal view returns (address payable sender) {
        return msg.sender;
    }
    function _transfer(address _from, address _to, uint _value, bytes memory _data)
    internal
    {
        require(balanceOf[_from] >= _value);
        balanceOf[_from] = SafeMath.sub(balanceOf[_from], _value);
        balanceOf[_to] = SafeMath.add(balanceOf[_to], _value);

        emit Transfer(_from, _to, _value);
    }
    function transfer(address _to, uint256 _value, bytes _data) public onlyPayloadSize(3) {
        require(balanceOf[msg.sender] >= _value);
        uint codeLength;

        assembly {
            codeLength := extcodesize(_to)
        }

        balanceOf[msg.sender] = sub(balanceOf[msg.sender], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);

        if(codeLength > 0) {
            ERC223ReceivingContract receiver = ERC223ReceivingContract(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }

        emit Transfer(msg.sender, _to, _value);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function safeWithdrawal(address _receiver, uint256 _amount) public onlyOwner {
        uint amountInWei = _amount * 1 ether;
        require(amountInWei < this.balance);
        _receiver.transfer(amountInWei);
    }
    function changePayRate(uint256 _payRate) public onlyOwner {
        require(_payRate >= 0);
        _totalSupply = _payRate;
    }
    function () payable public {
        createTokens();
        require(msg.value > 0);
        tokens = msg.value / 1 ether;
        uint256 tokenAmount = tokens * _totalSupply;
        require(balanceOf[msg.sender] >= tokenAmount);
        balanceOf[msg.sender] = sub(balanceOf[msg.sender], tokenAmount);
        balanceOf[this] = add(balanceOf[this], tokenAmount);
        Transfer(this, msg.sender, tokens);
    }
    function createTokens() internal returns (bytes32) {

        return keccak256(0);
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (y > x) revert();
        return x - y;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (x > MAX_UINT256 - y) revert();
        return x + y;
    }
}

