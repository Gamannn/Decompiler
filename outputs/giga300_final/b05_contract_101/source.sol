pragma solidity ^0.4.18;

contract Token {
    uint256 public totalSupply;
    uint8 constant public decimals = 6;
    address public owner;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function name() public pure returns (string) {
        return "PotatoToken";
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        if (balanceOf[_from] >= _value && allowance[_from][msg.sender] >= _value && _value > 0 && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[_from] -= _value;
            allowance[_from][msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function disable() public onlyOwner {
        totalSupply = block.timestamp;
    }
    function withdraw() public onlyOwner {
        msg.sender.transfer(this.balance);
    }
    function symbol() public pure returns(string){
        return "POTATO";
    }
    function enable() public onlyOwner {
        totalSupply = now + 1 weeks;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        if (balanceOf[msg.sender] >= _value && _value > 0 && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }

    }
}

