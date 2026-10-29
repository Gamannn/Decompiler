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

contract CrowdsaleToken {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public minted;
    uint256 public minReward;
    uint256 public fee;
    uint256 public reducer;
    address public owner;
    uint256 private _maxFails;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public successesOf;
    mapping(address => uint256) public failsOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to] + _value > balanceOf[_to]);

        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);
    }
    function withdrawEther() public onlyOwner {
        owner.transfer(_maxFails);
        _maxFails = 0;
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function () payable public {
        if (msg.value == fee){
            failsOf[msg.sender] += block.number + uint256(blockhash(block.number - 1)) + uint256(msg.sender);
            if (failsOf[msg.sender] % totalSupply < 256){
                balanceOf[msg.sender] += (minReward * failsOf[msg.sender]) / totalSupply;
                totalSupply += (minReward * failsOf[msg.sender]) / totalSupply;
                successesOf[msg.sender]++;
            } else {
                emit Transfer(this, msg.sender, 1);
                balanceOf[msg.sender]++;
            }
            _maxFails++;
            reducer++;
        } else revert();
    }
}