pragma solidity ^0.5.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        require(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);
        return c;
    }

}

contract CryptoToken {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    address public owner;
    address private _freeze;
    bool public paused = false;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public freezeOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    event Pause();
    event Unpause();
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier whenNotPaused() {
        require(!paused);
        _;
    }
    modifier whenPaused() {
        require(paused);
        _;
    }

    function () external payable {
    }
    function approve(address _spender, uint256 _value) public whenNotPaused returns (bool success) {
        require(_value > 0);
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public whenNotPaused returns (bool success) {
        require(_to != address(0x0));
        require(msg.sender == _from);

        require(_value > 0);

        require(balanceOf[_from] >= _value);
        require(balanceOf[_to].add(_value) >= balanceOf[_to]);

        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function freeze(address target, uint256 frozen) onlyPauser public returns (bool success) {
        require(frozen > 0);
        require(balanceOf[target] >= frozen);

        freezeOf[target] = freezeOf[target].sub(frozen);
        balanceOf[target] = balanceOf[target].add(frozen);
        emit Frozen(target, frozen);
        return true;
    }
    function Frozen(address target, uint256 frozen) public;
    function withdrawEther(uint256 amount) public onlyOwner {
        owner.transfer(amount);
    }
    function unpause() public onlyOwner {
        paused = false;
        emit Unpause();
    }
    function burn(uint256 _value) public returns (bool success) {
        require(!paused, "contrat is paused");
        require(balanceOf[msg.sender] >= _value, "balance not enough");

        assert(_value > 0);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        emit Burn(msg.sender, _value);
        return true;
    }
    function _freeze() public view returns (address) {
        return _freeze;
    }
    function unfreeze(address _to, uint256 _value) public returns (bool success) {
        require(paused == false);
        require((msg.sender == _freeze) || (msg.sender == owner));
        require(freezeOf[_to] >= _value);

        if (_value <= 0) revert();

        freezeOf[_to] = freezeOf[_to].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_to, address(0), _value);
        return true;
    }
    function pause() public onlyOwner {
        paused = true;
        emit Pause();
    }
    function transfer(address _to, uint256 _value) public whenNotPaused returns (bool success) {
        require(_to != address(0));
        require(_value > 0);
        require(balanceOf[msg.sender] > _value);
        require(balanceOf[_to].add(_value) > balanceOf[_to]);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        emit Transfer(msg.sender, _to, _value);
        return true;
    }
}

