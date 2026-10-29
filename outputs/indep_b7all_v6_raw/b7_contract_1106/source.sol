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

contract GBTToken {
    using SafeMath for uint256;
    address public GBTAddress;
    uint256 public totalSupply;
    bool public paused = false;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    string public name = "GBT";
    string public symbol = "GBT";
    uint8 public decimals = 18;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }

    function approve(address _spender, uint256 _value) whenNotPaused public returns (bool success) {
        return super.approve(_spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public whenNotPaused returns (bool) {
        super.transferFrom(_from,_to,_value);
    }
    function unpause() onlyOwner whenPaused public returns (bool) {
      paused = false;
      Unpause();
      return true;
    }
    function balanceOf(address who) public view returns (uint256) {
        return balances[who];
    }
    function pause() onlyOwner whenNotPaused returns (bool) {
      paused = true;
      Pause();
      return true;
    }
    function owner() public view returns (address) {
        return GBTAddress;
    }
    function setGBT(address _GBTAddress) external{
        require(GBTAddress==msg.sender);
        GBTAddress=_GBTAddress;
    }
    function transfer(address _to, uint256 _value) whenNotPaused public returns (bool) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(GBTAddress != address(0));
        GBTInterface(GBTAddress).addUser(_from);
        GBTInterface(GBTAddress).addUser(_to);

        super._transfer(_from, _to, _value);
    }
    function allowance(address _owner, address _spender) constant public returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        super.transferOwnership(newOwner);
    }
}

