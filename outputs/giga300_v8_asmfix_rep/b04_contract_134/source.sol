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

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract ERC20Token {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    address public owner;
    bool public paused = false;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public freezeOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event Pause();
    event Unpause();
    event Freeze(address indexed target, uint256 value);
    event Unfreeze(address indexed target, uint256 value);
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

    function () external payable {}
    function approve(address _spender, uint256 _value) public whenNotPaused returns (bool success) {
        require(_value > 0);
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address payable _to, uint256 _value) public whenNotPaused returns (bool success) {
        require(_to != address(0), "to address cannot be zero address");
        require(_from == msg.sender);
        require(_value > 0);
        require(balanceOf[_from] >= _value, "balance not enough");
        require(balanceOf[_to] + _value >= balanceOf[_to], "overflow");
        require(_value <= allowance[_from][msg.sender], "from allowance not enough");

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function freeze(address target, uint256 value) public whenNotPaused returns (bool success) {
        require(msg.sender == owner || msg.sender == owner, 'no permission');
        require(balanceOf[target] >= value, "address balance not enough");
        require(value > 0);
        balanceOf[target] = balanceOf[target].sub(value);
        freezeOf[target] = freezeOf[target].add(value);
        emit Freeze(target, value);
        return true;
    }
    function withdrawEther(uint256 amount) external onlyOwner {
        owner.transfer(amount);
    }
    function unpause() public onlyOwner {
      paused = false;
      emit Unpause();
    }
    function burn(uint256 _value) public whenNotPaused returns (bool success) {
        require(balanceOf[msg.sender] >= _value, "balance not enough");
        require(_value > 0);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        emit Burn(msg.sender, _value);
        return true;
    }
    function _freeze() public view returns (address) {
        return owner;
    }
    function unfreeze(address _target, uint256 _value) public whenNotPaused returns (bool success) {
        require((msg.sender == owner || msg.sender == owner), 'no permission');
        require(freezeOf[_target] >= _value, "freeze balance not enough");
        require(_value > 0);
        freezeOf[_target] = freezeOf[_target].sub(_value);
        balanceOf[_target] = balanceOf[_target].add(_value);
        emit Unfreeze(_target, _value);
        return true;
    }
    function pause() public onlyOwner {
        paused = true;
        emit Pause();
    }
    function transfer(address _to, uint256 _value) public whenNotPaused returns (bool success) {
        require(_to != address(0), "to address cannot be zero");
        require(_value > 0);
        require(balanceOf[msg.sender] > _value, "balance not enough");

        require(balanceOf[_to] + _value > balanceOf[_to]);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
}

