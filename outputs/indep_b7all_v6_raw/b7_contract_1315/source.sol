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

contract AzbitTokenInterface {
    function balanceOf(address _owner) public view returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract TokenSender {
    using SafeMath for uint256;
    address public owner;
    AzbitTokenInterface public azbitToken;
    bool public isOwner;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function contractTokenBalance() public view returns (uint256) {
        return azbitToken.balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function sendTokens(address _toAddress, uint256 _amount) external onlyOwner {
        _transfer(_toAddress, _amount);
    }
    function _transfer(address _toAddress, uint256 _amount) internal {
        require(azbitToken.transfer(_toAddress, _amount));
    }
    function sendTokensArray(address[] _addresses, uint256 _amount) external onlyOwner {
        require(_amount > 0, "Array length has to be greater than zero");
        for (uint i = 0; i < _addresses.length; i++) {
            require(azbitToken.transfer(_addresses[i], _amount), "Tokens were not transferred");
        }
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
}

