pragma solidity 0.5.16;

contract Acid {
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    address public dgdTokenContract;
    address public owner;
    event Refund(address indexed user, uint256 indexed dgds, uint256 refundAmount);
    modifier onlyOwner() {
      require(owner == msg.sender);
      _;
    }
    modifier unlessInitialized() {
      require(!isInitialized, "contract is already initialized");
      _;
    }
    modifier requireInitialized() {
      require(isInitialized, "contract is not initialized");
      _;
    }

    function init(uint256 _weiPerNanoDGD, address _dgdTokenContract) public onlyOwner() unlessInitialized() returns (bool _success) {
      require(_weiPerNanoDGD > 0, "rate cannot be zero");
      require(_dgdTokenContract != address(0), "DGD token contract cannot be empty");
      weiPerNanoDGD = _weiPerNanoDGD;
      dgdTokenContract = _dgdTokenContract;
      isInitialized = true;
      _success = true;
    }
    function () external payable {}
    function burn() public requireInitialized() returns (bool _success) {

      uint256 _amount = DGDInterface(dgdTokenContract).balanceOf(msg.sender);
      uint256 _wei = mul(_amount, weiPerNanoDGD);
      require(address(this).balance >= _wei, "Contract does not have enough funds");
      require(DGDInterface(dgdTokenContract).transferFrom(msg.sender, 0x0000000000000000000000000000000000000000, _amount), "No DGDs or DGD account not authorized");
      address _user = msg.sender;
      (_success,) = _user.call.value(_wei)('');
      require(_success, "Transfer of Ether failed");
      emit Refund(_user, _amount, _wei);
    }
}
