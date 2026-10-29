pragma solidity ^0.4.24;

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
    address public owner;
    bool public paused = false;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowed;
    string private _name;
    string private _symbol;
    uint8 private _decimals;
    uint256 public totalSupply;
    event Transfer(
      address indexed from,
      address indexed to,
      uint256 value
    );
    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event Pause();
    event Unpause();
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }
    modifier onlyOwner() {
      require(isOwner());
      _;
    }

    function () external payable {}
    function name() public view returns(string) {
      return _name;
    }
    function approve(address spender, uint256 value) public whenNotPaused returns (bool) {
      require(spender != address(0));

      _allowed[msg.sender][spender] = value;
      emit Approval(msg.sender, spender, value);
      return true;
    }
    function transferFrom(
      address from,
      address to,
      uint256 value
    )
    public
    whenNotPaused
    returns (bool)
    {
      _allowed[from][msg.sender] = _allowed[from][msg.sender].sub(value);
      _transfer(from, to, value);
      emit Approval(from, msg.sender, _allowed[from][msg.sender]);
      return true;
    }
    function _transfer(address from, address to, uint256 value) internal {
      require(to != address(0));

      _balances[from] = _balances[from].sub(value);
      _balances[to] = _balances[to].add(value);
      emit Transfer(from, to, value);
    }
    function decimals() public view returns(uint8) {
      return _decimals;
    }
    function increaseAllowance(
      address _spender,
      uint256 _addedValue
    )
      public
      whenNotPaused
      returns (bool success)
    {
      require(_spender != address(0));

      _allowed[msg.sender][_spender] = (
        _allowed[msg.sender][_spender].add(_addedValue));
      emit Approval(msg.sender, _spender, _allowed[msg.sender][_spender]);
      return true;
    }
    function withdrawEther(uint amount) external onlyOwner {
        owner.transfer(amount);
    }
    function unpause() public onlyOwner whenPaused {
      paused = false;
      emit Unpause();
    }
    function balanceOf(address who) public view returns (uint256) {
      return _balances[who];
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function pause() public onlyOwner whenNotPaused {
      paused = true;
      emit Pause();
    }
    function isOwner() public view returns(bool) {
      return msg.sender == owner;
    }
    function symbol() public view returns(string) {
      return _symbol;
    }
    function decreaseAllowance(
      address spender,
      uint256 subtractedValue
    )
    public
    whenNotPaused
    returns (bool success) {
      require(spender != address(0));

      _allowed[msg.sender][spender] = (
        _allowed[msg.sender][spender].sub(subtractedValue));
      emit Approval(msg.sender, spender, _allowed[msg.sender][spender]);
      return true;
    }
    function transfer(address to, uint256 value) public whenNotPaused returns (bool) {
      _transfer(msg.sender, to, value);
      return true;
    }
    function allowance(
      address owner,
      address spender
     )
      public
      view
      returns (uint256)
    {
      return _allowed[owner][spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

